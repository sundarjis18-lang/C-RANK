import fs from 'node:fs';
import { WASI } from 'node:wasi';

const wasmFile = process.argv[2];
if (!wasmFile) {
  console.error('Missing wasm file path');
  process.exit(1);
}

const wasi = new WASI({
  version: 'preview1',
  args: [wasmFile],
  env: {},
  stdin: 0,
  stdout: 1,
  stderr: 2,
});

const importObj = wasi.getImportObject();
const baseEnv = importObj.env || {};
importObj.env = new Proxy(baseEnv, {
  get(target, prop) {
    if (prop in target) return target[prop];
    return () => 0;
  },
});

const wasm = await WebAssembly.compile(fs.readFileSync(wasmFile));
const instance = await WebAssembly.instantiate(wasm, importObj);
const rc = wasi.start(instance);
process.exit(typeof rc === 'number' ? rc : 0);
