from executor import test_user_solution, execute_user_code, find_gcc_compiler
from challenges_data import CHALLENGES

print("=" * 65)
print("C-RANK C PROGRAMMING ARENA - COMPILER & CHALLENGE VERIFICATION")
print("=" * 65)
print("Detected GCC:", find_gcc_compiler())
print()

all_ok = True
for ch in CHALLENGES:
    res = test_user_solution(ch["solution_code"], ch["test_cases"], ch["function_name"])
    passed = res.get("all_passed", False)
    count = f"{res.get('passed_count')}/{res.get('total_count')}"
    status = "OK" if passed else "FAILED"
    print(f"[{status}] Challenge {ch['id']:02d}: {ch['title']} -> {count} ({res.get('runtime_ms', 0)} ms)")
    if not passed:
        all_ok = False
        print("  General Error:", res.get("general_error"))
        for r in res.get("results", []):
            if not r["passed"]:
                print("   Mismatch:", r)

print("\n" + "=" * 65)
print("VERIFYING THAT ALL 10 STARTER CODES CONTAIN INTENTIONAL BUGS:")
print("=" * 65)
starter_ok = True
for ch in CHALLENGES:
    res = test_user_solution(ch["starter_code"], ch["test_cases"], ch["function_name"])
    fails_as_expected = not res.get("all_passed", False)
    if not fails_as_expected:
        starter_ok = False
    print(
        f"[{'OK' if fails_as_expected else 'FAIL'}] Challenge {ch['id']:02d} starter fails as expected: "
        f"{fails_as_expected} (Passed {res.get('passed_count')}/{res.get('total_count')})"
    )

print("\n" + "=" * 65)
print("TESTING STANDALONE C EXECUTION FEATURES:")
print("=" * 65)
run_ok = execute_user_code(CHALLENGES[1]["solution_code"], stdin_data="10 20")
print("[OK]" if run_ok["status"] == "success" and "Larger: 20" in run_ok["output"] else "[FAIL]", "Run Code + scanf():", run_ok)

compile_err = execute_user_code('#include <stdio.h>\nint main() { int x = ; return 0; }\n')
print("[OK]" if compile_err["status"] == "error" and "COMPILATION ERROR" in (compile_err["error"] or "") else "[FAIL]", "Compilation Error handling:", compile_err["status"])

timeout_err = execute_user_code('#include <stdio.h>\nint main() { while(1) {} return 0; }\n')
print("[OK]" if timeout_err["status"] == "error" and "timed out" in (timeout_err["error"] or "").lower() else "[FAIL]", "Infinite Loop timeout:", timeout_err["error"])

security_err = execute_user_code('#include <stdio.h>\n#include <stdlib.h>\nint main() { system("echo hi"); return 0; }\n')
print("[OK]" if security_err["status"] == "error" and "SECURITY ALERT" in (security_err["error"] or "") else "[FAIL]", "Sandbox security block:", security_err["error"])

print("\n" + "=" * 65)
if all_ok and starter_ok:
    print("ALL 10 C CHALLENGES VERIFIED SUCCESSFULLY!")
else:
    print("VERIFICATION ISSUES DETECTED!")
print("=" * 65)
