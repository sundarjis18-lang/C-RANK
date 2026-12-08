import fs from 'node:fs';
import path from 'node:path';
import readline from 'node:readline';
import { createRequire } from 'node:module';
import { gunzipSync } from 'node:zlib';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const wasmBase = path.resolve(__dirname, 'node_modules/@omni-wasm/cpp/src/wasm');

function stripAnsi(str) {
  return str.replace(/\x1b\[[0-9;]*m/g, '');
}

function loadTree(srcDir, vfsRoot) {
  const files = new Map();
  const dirs = [];
  function walk(src, vfs) {
    dirs.push(vfs);
    for (const ent of fs.readdirSync(src, { withFileTypes: true })) {
      const sp = path.join(src, ent.name);
      const vp = `${vfs}/${ent.name}`;
      if (ent.isDirectory()) walk(sp, vp);
      else files.set(vp, new Uint8Array(fs.readFileSync(sp)));
    }
  }
  walk(srcDir, vfsRoot);
  return { files, dirs };
}

function populate(FS, tree) {
  for (const d of tree.dirs) { try { FS.mkdir(d); } catch {} }
  for (const [p, d] of tree.files) { FS.writeFile(p, d); }
  try { FS.mkdir('/tmp'); } catch {}
  try { FS.mkdir('/work'); } catch {}
}

// Preload Clang, LLD, and WASI C sysroot once in memory
const require = createRequire(import.meta.url);
const createClang = require(path.join(wasmBase, 'clang.cjs'));
const createLld = require(path.join(wasmBase, 'lld.cjs'));

const clangBin = gunzipSync(fs.readFileSync(path.join(wasmBase, 'clang.wasm.gz'))).buffer;
const lldBin = gunzipSync(fs.readFileSync(path.join(wasmBase, 'lld.wasm.gz'))).buffer;

const includeTree = loadTree(path.join(wasmBase, 'sysroot/include/wasm32-wasip1'), '/sysroot/include/wasm32-wasip1');
const clangResTree = loadTree(path.join(wasmBase, 'sysroot/lib/clang'), '/sysroot/lib/clang');
const libFiles = new Map();
for (const fname of ['crt1.o', 'libc.a', 'libm.a']) {
  libFiles.set(
    `/sysroot/lib/wasm32-wasip1/${fname}`,
    new Uint8Array(fs.readFileSync(path.join(wasmBase, 'sysroot/lib/wasm32-wasip1', fname)))
  );
}

async function compileC(code, wasmOutPath) {
  const compileOut = [];
  const compileErr = [];

  const clangMod = await createClang({
    noInitialRun: true,
    thisProgram: 'clang',
    print: (t) => compileOut.push(t),
    printErr: (t) => compileErr.push(t),
    wasmBinary: clangBin.slice(0),
    locateFile: (p) => path.join(wasmBase, p),
  });
  try { clangMod.FS.mkdir('/sysroot'); } catch {}
  try { clangMod.FS.mkdir('/sysroot/include'); } catch {}
  try { clangMod.FS.mkdir('/sysroot/lib'); } catch {}
  populate(clangMod.FS, includeTree);
  populate(clangMod.FS, clangResTree);
  clangMod.FS.writeFile('/work/solution.c', code);

  const cExit = clangMod.callMain([
    '-std=c11',
    '-Wall',
    '-Wextra',
    '-target', 'wasm32-wasip1',
    '--sysroot=/sysroot',
    '-resource-dir', '/sysroot/lib/clang/22',
    '-O0',
    '-c',
    '-o', '/work/solution.o',
    '/work/solution.c',
  ]);

  const diagText = stripAnsi(compileErr.join('\n')).replaceAll('/work/', '').trim();
  if (cExit !== 0) {
    return {
      success: false,
      compile_error: diagText || 'Compilation failed.',
      warnings: '',
    };
  }

  const objData = clangMod.FS.readFile('/work/solution.o');
  const linkErr = [];
  const lldMod = await createLld({
    noInitialRun: true,
    thisProgram: 'wasm-ld',
    print: () => {},
    printErr: (t) => linkErr.push(t),
    wasmBinary: lldBin.slice(0),
    locateFile: (p) => path.join(wasmBase, p),
  });
  try { lldMod.FS.mkdir('/sysroot'); } catch {}
  try { lldMod.FS.mkdir('/sysroot/lib'); } catch {}
  try { lldMod.FS.mkdir('/sysroot/lib/wasm32-wasip1'); } catch {}
  try { lldMod.FS.mkdir('/work'); } catch {}
  for (const [vp, data] of libFiles) {
    lldMod.FS.writeFile(vp, data);
  }
  lldMod.FS.writeFile('/work/solution.o', objData);

  const lldExit = lldMod.callMain([
    '--allow-undefined',
    '-z', 'stack-size=1048576',
    '-L/sysroot/lib/wasm32-wasip1',
    '/sysroot/lib/wasm32-wasip1/crt1.o',
    '/work/solution.o',
    '-lc', '-lm',
    '-o', '/work/solution.wasm',
  ]);

  if (lldExit !== 0) {
    return {
      success: false,
      compile_error: stripAnsi(linkErr.join('\n')).replaceAll('/work/', '').trim() || 'Linking failed.',
      warnings: '',
    };
  }

  fs.writeFileSync(wasmOutPath, lldMod.FS.readFile('/work/solution.wasm'));
  return {
    success: true,
    compile_error: null,
    warnings: diagText,
  };
}

// Signal readiness to Python host
process.stdout.write(JSON.stringify({ ready: true }) + '\n');

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
for await (const line of rl) {
  if (!line.trim()) continue;
  try {
    const req = JSON.parse(line);
    const res = await compileC(req.code, req.wasmOutPath);
    process.stdout.write(JSON.stringify(res) + '\n');
  } catch (err) {
    process.stdout.write(JSON.stringify({
      success: false,
      compile_error: String(err),
      warnings: '',
    }) + '\n');
  }
}
