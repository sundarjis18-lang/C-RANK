import os
import re
import glob
import json
import time
import atexit
import shutil
import tempfile
import threading
import subprocess

# Throttle concurrent C compilation & execution to protect host CPU and RAM under 60-user LAN load
EXECUTION_SEMAPHORE = threading.Semaphore(10)

# Allowed standard beginner C headers
ALLOWED_HEADERS = {
    "stdio.h",
    "stdlib.h",
    "string.h",
    "math.h",
    "ctype.h",
    "stdbool.h",
    "limits.h",
    "float.h",
}

# Disallowed dangerous APIs/patterns for isolated sandbox safety
DANGEROUS_PATTERNS = [
    (r"\bsystem\s*\(", "Use of system() is restricted in this arena."),
    (r"\bpopen\s*\(", "Use of popen() is restricted in this arena."),
    (r"\b_popen\s*\(", "Use of _popen() is restricted in this arena."),
    (r"\bfork\s*\(", "Process spawning via fork() is restricted in this arena."),
    (r"\bexecl[pe]?\s*\(", "Process execution calls are restricted in this arena."),
    (r"\bexecv[pe]?\s*\(", "Process execution calls are restricted in this arena."),
    (r"\bfopen\s*\(", "File I/O (fopen) is restricted in this arena."),
    (r"\bfreopen\s*\(", "File I/O (freopen) is restricted in this arena."),
    (r"\bremove\s*\(", "Filesystem operations are restricted in this arena."),
    (r"\brename\s*\(", "Filesystem operations are restricted in this arena."),
    (r"\bgetenv\s*\(", "Environment access via getenv() is restricted in this arena."),
    (r"\b__asm__\b|\basm\s*\(", "Inline assembly is restricted in this arena."),
]

_cached_gcc_path: str | None = None
_native_exec_blocked: bool = False

_WASM_RUNTIME_DIR = os.path.join(os.path.dirname(__file__), "c_wasm_runtime")
_WASM_DAEMON_SCRIPT = os.path.join(_WASM_RUNTIME_DIR, "c_wasm_daemon.mjs")
_WASM_RUN_SCRIPT = os.path.join(_WASM_RUNTIME_DIR, "c_wasm_run.mjs")
_WASM_COMPILER_LOCK = threading.Lock()
_wasm_daemon_proc: subprocess.Popen | None = None


def find_gcc_compiler() -> str | None:
    """
    Locate a working GCC (or Clang) C compiler on PATH or common Windows/MinGW/WinLibs locations.
    """
    global _cached_gcc_path
    if _cached_gcc_path and os.path.exists(_cached_gcc_path):
        return _cached_gcc_path

    for name in ("gcc", "clang", "cc"):
        found = shutil.which(name)
        if found:
            _cached_gcc_path = found
            return found

    if os.name == "nt":
        local_app = os.environ.get("LOCALAPPDATA", "")
        prog_files = os.environ.get("ProgramFiles", r"C:\Program Files")
        prog_files_x86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")
        candidate_globs = [
            os.path.join(local_app, "Microsoft", "WinGet", "Packages", "*WinLibs*", "**", "bin", "gcc.exe"),
            os.path.join(local_app, "Microsoft", "WinGet", "Packages", "*MinGW*", "**", "bin", "gcc.exe"),
            os.path.join(local_app, "Microsoft", "WinGet", "Links", "gcc.exe"),
            r"C:\mingw64\bin\gcc.exe",
            r"C:\MinGW\bin\gcc.exe",
            r"C:\msys64\ucrt64\bin\gcc.exe",
            r"C:\msys64\mingw64\bin\gcc.exe",
            r"C:\TDM-GCC-64\bin\gcc.exe",
            os.path.join(prog_files, "LLVM", "bin", "clang.exe"),
            os.path.join(prog_files, "CodeBlocks", "MinGW", "bin", "gcc.exe"),
            os.path.join(prog_files_x86, "Dev-Cpp", "MinGW64", "bin", "gcc.exe"),
        ]
        for pattern in candidate_globs:
            matches = glob.glob(pattern, recursive=True)
            for m in matches:
                if os.path.isfile(m):
                    _cached_gcc_path = m
                    return m

    return None


def _wasm_runtime_available() -> bool:
    return bool(
        shutil.which("node")
        and os.path.isfile(_WASM_DAEMON_SCRIPT)
        and os.path.isfile(_WASM_RUN_SCRIPT)
        and os.path.isdir(os.path.join(_WASM_RUNTIME_DIR, "node_modules", "@omni-wasm", "cpp"))
    )


def _shutdown_wasm_daemon():
    global _wasm_daemon_proc
    if _wasm_daemon_proc and _wasm_daemon_proc.poll() is None:
        try:
            _wasm_daemon_proc.terminate()
        except Exception:
            pass
    _wasm_daemon_proc = None


atexit.register(_shutdown_wasm_daemon)


def _get_wasm_daemon() -> subprocess.Popen:
    global _wasm_daemon_proc
    if _wasm_daemon_proc and _wasm_daemon_proc.poll() is None:
        return _wasm_daemon_proc

    node_bin = shutil.which("node")
    if not node_bin:
        raise RuntimeError("Node.js runtime not found for WASM C sandbox.")

    proc = subprocess.Popen(
        [node_bin, "--no-warnings", _WASM_DAEMON_SCRIPT],
        cwd=_WASM_RUNTIME_DIR,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        bufsize=1,
        creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
    )
    ready_line = proc.stdout.readline()
    if not ready_line:
        err = proc.stderr.read()
        proc.kill()
        raise RuntimeError(f"WASM C compiler failed to initialize: {err}")

    _wasm_daemon_proc = proc
    return proc


def validate_c_code_safety(code: str) -> tuple[bool, str]:
    """
    Static safety check for beginner C submissions:
    - Restrict #include directives to standard safe headers.
    - Block dangerous OS/process/file calls.
    """
    if not code or not code.strip():
        return False, "Source code cannot be empty."

    if len(code) > 50000:
        return False, "Source code exceeds maximum allowed size (50 KB)."

    for match in re.finditer(r"^\s*#\s*include\s*([<\"])([^>\"]+)[>\"]", code, re.MULTILINE):
        delim, header = match.group(1), match.group(2).strip()
        if delim == '"' or "/" in header or "\\" in header or ".." in header:
            return False, f"Custom or path-based header '#include {delim}{header}' is restricted."
        if header not in ALLOWED_HEADERS:
            return False, f"Header '<{header}>' is restricted in this beginner C arena."

    for pattern, message in DANGEROUS_PATTERNS:
        if re.search(pattern, code):
            return False, message

    return True, ""


def _format_runtime_error(returncode: int, stderr: str) -> str:
    """
    Produce clear beginner-friendly runtime error descriptions from process exit codes.
    """
    details = stderr.strip()
    lower = details.lower()
    if "divide by zero" in lower or "remainder by zero" in lower:
        return "Runtime Error: Division by zero."
    if "memory access out of bounds" in lower:
        return "Runtime Error: Memory access out of bounds (array index out of range)."
    if "unreachable" in lower:
        return "Runtime Error: Abnormal program termination (unreachable instruction)."

    if os.name == "nt":
        unsigned_code = returncode & 0xFFFFFFFF
        if unsigned_code == 0xC0000005:
            msg = "Runtime Error: Segmentation fault / invalid memory access (0xC0000005)."
        elif unsigned_code == 0xC0000094:
            msg = "Runtime Error: Division by zero (0xC0000094)."
        elif unsigned_code == 0xC00000FD:
            msg = "Runtime Error: Stack overflow (0xC00000FD)."
        else:
            msg = f"Runtime Error: Program exited with non-zero code {returncode}."
    else:
        if returncode == -11:
            msg = "Runtime Error: Segmentation fault (SIGSEGV)."
        elif returncode == -8:
            msg = "Runtime Error: Arithmetic / division by zero error (SIGFPE)."
        else:
            msg = f"Runtime Error: Program exited with non-zero code {returncode}."

    return f"{msg}\n{details}" if details else msg


def _compile_with_gcc(c_code: str, work_dir: str) -> dict:
    gcc = find_gcc_compiler()
    if not gcc:
        return {
            "success": False,
            "mode": "native",
            "artifact_path": None,
            "compile_error": "GCC compiler was not found on this host.",
            "warnings": "",
        }

    src_path = os.path.join(work_dir, "solution.c")
    exe_name = "solution.exe" if os.name == "nt" else "solution"
    exe_path = os.path.join(work_dir, exe_name)

    with open(src_path, "w", encoding="utf-8") as f:
        f.write(c_code)

    env = os.environ.copy()
    gcc_dir = os.path.dirname(gcc)
    if gcc_dir and gcc_dir not in env.get("PATH", ""):
        env["PATH"] = gcc_dir + os.pathsep + env.get("PATH", "")

    cmd = [gcc, "-std=c11", "-Wall", "-Wextra", "-O0", src_path, "-o", exe_path, "-lm"]

    try:
        proc = subprocess.run(
            cmd,
            cwd=work_dir,
            env=env,
            capture_output=True,
            text=True,
            timeout=10.0,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
        )
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "mode": "native",
            "artifact_path": None,
            "compile_error": "Compilation timed out (10s limit exceeded).",
            "warnings": "",
        }
    except Exception as e:
        return {
            "success": False,
            "mode": "native",
            "artifact_path": None,
            "compile_error": f"Compiler launch failed: {str(e)}",
            "warnings": "",
        }

    raw_stderr = (proc.stderr or "").replace(src_path, "solution.c").replace(work_dir + os.sep, "")
    if proc.returncode != 0 or not os.path.exists(exe_path):
        return {
            "success": False,
            "mode": "native",
            "artifact_path": None,
            "compile_error": raw_stderr.strip() or "Compilation failed with unknown error.",
            "warnings": "",
        }

    return {
        "success": True,
        "mode": "native",
        "artifact_path": exe_path,
        "compile_error": None,
        "warnings": raw_stderr.strip(),
    }


def _compile_with_wasm(c_code: str, work_dir: str) -> dict:
    wasm_path = os.path.join(work_dir, "solution.wasm")
    with _WASM_COMPILER_LOCK:
        try:
            proc = _get_wasm_daemon()
            proc.stdin.write(json.dumps({"code": c_code, "wasmOutPath": wasm_path}) + "\n")
            proc.stdin.flush()
            resp_line = proc.stdout.readline()
            if not resp_line:
                _shutdown_wasm_daemon()
                return {
                    "success": False,
                    "mode": "wasm",
                    "artifact_path": None,
                    "compile_error": "WASM C compiler worker closed unexpectedly.",
                    "warnings": "",
                }
            res = json.loads(resp_line)
        except Exception as e:
            _shutdown_wasm_daemon()
            return {
                "success": False,
                "mode": "wasm",
                "artifact_path": None,
                "compile_error": f"WASM C compilation failed: {str(e)}",
                "warnings": "",
            }

    if not res.get("success") or not os.path.exists(wasm_path):
        return {
            "success": False,
            "mode": "wasm",
            "artifact_path": None,
            "compile_error": res.get("compile_error") or "Compilation failed.",
            "warnings": "",
        }

    return {
        "success": True,
        "mode": "wasm",
        "artifact_path": wasm_path,
        "compile_error": None,
        "warnings": res.get("warnings") or "",
    }


def _run_native_binary(exe_path: str, work_dir: str, prepared_stdin: str, timeout: float) -> dict:
    env = os.environ.copy()
    gcc = find_gcc_compiler()
    if gcc:
        gcc_dir = os.path.dirname(gcc)
        if gcc_dir and gcc_dir not in env.get("PATH", ""):
            env["PATH"] = gcc_dir + os.pathsep + env.get("PATH", "")

    start_time = time.perf_counter()
    proc = subprocess.run(
        [exe_path],
        input=prepared_stdin,
        cwd=work_dir,
        env=env,
        capture_output=True,
        text=True,
        timeout=timeout,
        creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
    )
    elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)

    if proc.returncode != 0:
        return {
            "success": False,
            "stdout": proc.stdout or "",
            "stderr": _format_runtime_error(proc.returncode, proc.stderr or ""),
            "exit_code": proc.returncode,
            "runtime_ms": elapsed_ms,
        }

    return {
        "success": True,
        "stdout": proc.stdout or "",
        "stderr": proc.stderr or "",
        "exit_code": 0,
        "runtime_ms": elapsed_ms,
    }


def _run_wasm_binary(wasm_path: str, work_dir: str, prepared_stdin: str, timeout: float) -> dict:
    node_bin = shutil.which("node")
    if not node_bin:
        return {
            "success": False,
            "stdout": "",
            "stderr": "Node.js runtime not found for WASM execution.",
            "exit_code": -3,
            "runtime_ms": 0.0,
        }

    start_time = time.perf_counter()
    try:
        proc = subprocess.run(
            [node_bin, "--no-warnings", _WASM_RUN_SCRIPT, wasm_path],
            input=prepared_stdin,
            cwd=work_dir,
            capture_output=True,
            text=True,
            timeout=timeout,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
        )
        elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)

        if proc.returncode != 0:
            return {
                "success": False,
                "stdout": proc.stdout or "",
                "stderr": _format_runtime_error(proc.returncode, proc.stderr or ""),
                "exit_code": proc.returncode,
                "runtime_ms": elapsed_ms,
            }

        return {
            "success": True,
            "stdout": proc.stdout or "",
            "stderr": proc.stderr or "",
            "exit_code": 0,
            "runtime_ms": elapsed_ms,
        }
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "stdout": "",
            "stderr": f"Execution timed out ({timeout}s limit exceeded - potential infinite loop!)",
            "exit_code": -2,
            "runtime_ms": round(timeout * 1000, 2),
        }
    except Exception as e:
        return {
            "success": False,
            "stdout": "",
            "stderr": f"Runtime execution error: {str(e)}",
            "exit_code": -3,
            "runtime_ms": 0.0,
        }


def compile_c_source(c_code: str, work_dir: str) -> dict:
    """
    Compile C source code in an isolated temporary directory.
    Prefers native GCC compilation; uses Clang-WASM + WASI when native .exe execution is blocked
    by host Application Control policies (WinError 4551) or when GCC is unavailable.
    """
    is_safe, error_msg = validate_c_code_safety(c_code)
    if not is_safe:
        return {
            "success": False,
            "mode": "none",
            "artifact_path": None,
            "compile_error": f"SECURITY ALERT: {error_msg}",
            "warnings": "",
        }

    if not _native_exec_blocked and find_gcc_compiler():
        return _compile_with_gcc(c_code, work_dir)

    if _wasm_runtime_available():
        return _compile_with_wasm(c_code, work_dir)

    return _compile_with_gcc(c_code, work_dir)


def run_compiled_binary(comp: dict, c_code: str, work_dir: str, stdin_data: str = "", timeout: float = 2.0) -> dict:
    """
    Execute compiled binary in an isolated working directory with stdin and strict timeout.
    If Windows Application Control blocks executing a newly compiled native .exe (WinError 4551),
    seamlessly compile and run inside the sanctioned WASI WebAssembly sandbox.
    """
    global _native_exec_blocked
    prepared_stdin = stdin_data or ""
    if prepared_stdin and not prepared_stdin.endswith("\n"):
        prepared_stdin += "\n"

    if comp["mode"] == "wasm":
        return _run_wasm_binary(comp["artifact_path"], work_dir, prepared_stdin, timeout)

    try:
        return _run_native_binary(comp["artifact_path"], work_dir, prepared_stdin, timeout)
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "stdout": "",
            "stderr": f"Execution timed out ({timeout}s limit exceeded - potential infinite loop!)",
            "exit_code": -2,
            "runtime_ms": round(timeout * 1000, 2),
        }
    except OSError as e:
        # Windows Smart App Control / AppLocker blocks unsigned .exe execution (WinError 4551)
        if getattr(e, "winerror", None) == 4551 and _wasm_runtime_available():
            _native_exec_blocked = True
            wasm_comp = _compile_with_wasm(c_code, work_dir)
            if not wasm_comp["success"]:
                return {
                    "success": False,
                    "stdout": "",
                    "stderr": wasm_comp["compile_error"] or "Compilation failed.",
                    "exit_code": -1,
                    "runtime_ms": 0.0,
                }
            comp["mode"] = "wasm"
            comp["artifact_path"] = wasm_comp["artifact_path"]
            return _run_wasm_binary(comp["artifact_path"], work_dir, prepared_stdin, timeout)
        return {
            "success": False,
            "stdout": "",
            "stderr": f"Runtime execution error: {str(e)}",
            "exit_code": -3,
            "runtime_ms": 0.0,
        }
    except Exception as e:
        return {
            "success": False,
            "stdout": "",
            "stderr": f"Runtime execution error: {str(e)}",
            "exit_code": -3,
            "runtime_ms": 0.0,
        }


def _normalize_output(text: str) -> str:
    """
    Normalize program stdout for beginner-friendly exact line comparison:
    - Convert CRLF to LF
    - Strip trailing whitespace on each line
    - Strip leading/trailing blank lines
    """
    lines = (text or "").replace("\r\n", "\n").replace("\r", "\n").split("\n")
    cleaned = [line.rstrip() for line in lines]
    while cleaned and cleaned[0] == "":
        cleaned.pop(0)
    while cleaned and cleaned[-1] == "":
        cleaned.pop()
    return "\n".join(cleaned)


def execute_user_code(user_code: str, stdin_data: str = "") -> dict:
    """
    Compile and execute user C code standalone (for 'Run Code' button).
    """
    with EXECUTION_SEMAPHORE:
        with tempfile.TemporaryDirectory(prefix="pyrank_c_", ignore_cleanup_errors=True) as work_dir:
            comp = compile_c_source(user_code, work_dir)
            if not comp["success"]:
                return {
                    "status": "error",
                    "output": "",
                    "error": f"COMPILATION ERROR:\n{comp['compile_error']}",
                    "runtime_ms": 0.0,
                }

            res = run_compiled_binary(comp, user_code, work_dir, stdin_data=stdin_data, timeout=2.0)
            warnings = comp.get("warnings") or ""
            output_text = res["stdout"]
            if warnings and res["success"]:
                err_msg = f"Compiler Warnings:\n{warnings}"
            elif not res["success"]:
                err_msg = res["stderr"]
            else:
                err_msg = res["stderr"] if res["stderr"] else None

            return {
                "status": "success" if res["success"] else "error",
                "output": output_text,
                "error": err_msg,
                "runtime_ms": res["runtime_ms"],
            }


def test_user_solution(user_code: str, test_cases: list, function_name: str = "main") -> dict:
    """
    Compile user C code once and run it against each stdin/stdout test case.
    """
    with EXECUTION_SEMAPHORE:
        with tempfile.TemporaryDirectory(prefix="pyrank_c_test_", ignore_cleanup_errors=True) as work_dir:
            comp = compile_c_source(user_code, work_dir)
            if not comp["success"]:
                compile_err = comp["compile_error"] or "Compilation failed."
                results = []
                for tc in test_cases:
                    is_hidden = tc.get("hidden", False)
                    results.append({
                        "passed": False,
                        "input": "HIDDEN_TEST_CASE" if is_hidden else tc.get("input", ""),
                        "expected": "CONFIDENTIAL" if is_hidden else tc.get("expected", ""),
                        "actual": "Compilation Error",
                        "stdout": "",
                        "error": compile_err,
                        "runtime_ms": 0.0,
                        "hidden": is_hidden,
                    })
                return {
                    "all_passed": False,
                    "passed_count": 0,
                    "total_count": len(test_cases),
                    "results": results,
                    "general_error": f"COMPILATION ERROR:\n{compile_err}",
                    "stdout": "",
                    "runtime_ms": 0.0,
                }

            results = []
            total_runtime_ms = 0.0
            first_stdout = ""

            for idx, tc in enumerate(test_cases):
                raw_input = str(tc.get("input", ""))
                expected_raw = str(tc.get("expected", ""))
                is_hidden = bool(tc.get("hidden", False))

                run_res = run_compiled_binary(comp, user_code, work_dir, stdin_data=raw_input, timeout=2.0)
                total_runtime_ms += run_res["runtime_ms"]
                if idx == 0:
                    first_stdout = run_res["stdout"]

                norm_actual = _normalize_output(run_res["stdout"])
                norm_expected = _normalize_output(expected_raw)

                passed = bool(run_res["success"]) and (norm_actual == norm_expected)
                err_msg = None if run_res["success"] else run_res["stderr"]
                if run_res["success"] and not passed:
                    err_msg = "Output did not match expected output."

                results.append({
                    "passed": passed,
                    "input": "HIDDEN_TEST_CASE" if (is_hidden and not passed) else raw_input,
                    "expected": "CONFIDENTIAL" if (is_hidden and not passed) else expected_raw,
                    "actual": "CONFIDENTIAL" if (is_hidden and not passed and not err_msg) else (norm_actual if run_res["success"] else (run_res["stderr"] or "Runtime Error")),
                    "stdout": run_res["stdout"],
                    "error": err_msg,
                    "runtime_ms": run_res["runtime_ms"],
                    "hidden": is_hidden,
                })

            all_passed = all(r["passed"] for r in results) if results else False
            passed_count = sum(1 for r in results if r["passed"])

            return {
                "all_passed": all_passed,
                "passed_count": passed_count,
                "total_count": len(results),
                "results": results,
                "general_error": None,
                "stdout": first_stdout,
                "runtime_ms": round(total_runtime_ms, 2),
            }
