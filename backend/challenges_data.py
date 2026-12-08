"""
PYRANK: C PROGRAMMING DEBUGGING ARENA
10 Beginner-Level C Debugging Challenges & Test Cases
"""

CHALLENGES = [
    {
        "id": 1,
        "title": "Number Detective",
        "difficulty": "Beginner",
        "points": 100,
        "category": "If-Else Conditions",
        "story": "The number classification sensor is reporting zero as positive and failing to compile on the final line. Debug the conditional branches!",
        "description": "Identify whether an integer entered by the user is positive, negative, or zero, and print Positive, Negative, or Zero.",
        "instructions": (
            "1. Read an integer `num` using `scanf(\"%d\", &num)`.\n"
            "2. Fix the `if` condition so `0` is not treated as positive (`>` instead of `>=`).\n"
            "3. Fix the `else if` condition to check `num < 0` for Negative.\n"
            "4. Fix the missing semicolon on the `Zero` output line.\n"
            "5. Expected outputs: `Positive`, `Negative`, or `Zero`."
        ),
        "hints": [
            "Zero is neither positive nor negative, so positive numbers must satisfy `num > 0` (not `num >= 0`).",
            "Check the second condition: negative numbers satisfy `num < 0`.",
            "Every `printf(...)` statement in C must end with a semicolon `;`."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int num;\n"
            "    scanf(\"%d\", &num);\n\n"
            "    if (num >= 0) {\n"
            "        printf(\"Positive\\n\");\n"
            "    } else if (num > 0) {\n"
            "        printf(\"Negative\\n\");\n"
            "    } else {\n"
            "        printf(\"Zero\\n\")\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int num;\n"
            "    scanf(\"%d\", &num);\n\n"
            "    if (num > 0) {\n"
            "        printf(\"Positive\\n\");\n"
            "    } else if (num < 0) {\n"
            "        printf(\"Negative\\n\");\n"
            "    } else {\n"
            "        printf(\"Zero\\n\");\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "15", "expected": "Positive", "hidden": False},
            {"input": "-8", "expected": "Negative", "hidden": False},
            {"input": "0", "expected": "Zero", "hidden": False},
            {"input": "-1", "expected": "Negative", "hidden": True},
            {"input": "100", "expected": "Positive", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 2,
        "title": "The Bigger Winner",
        "difficulty": "Beginner",
        "points": 100,
        "category": "Relational Operators & If-Else",
        "story": "The arena scoreboard comparator is overwriting values instead of comparing them and printing the wrong winner!",
        "description": "Compare two integers entered by the user and print Larger: <number>, or Equal if both numbers are equal.",
        "instructions": (
            "1. Read two integers `a` and `b` using `scanf(\"%d %d\", &a, &b)`.\n"
            "2. Fix the equality check in `if (a = b)` (`==` instead of `=`).\n"
            "3. Fix which variable is printed when `a < b` vs when `a > b`.\n"
            "4. Print `Equal` when both are equal, or `Larger: <value>` otherwise."
        ),
        "hints": [
            "In C, `a = b` assigns `b` to `a`. Use `a == b` to compare them.",
            "When `a < b` is true, `b` is the larger number, so print `b`.",
            "In the `else` branch (`a > b`), print `a` as the larger number."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int a, b;\n"
            "    scanf(\"%d %d\", &a, &b);\n\n"
            "    if (a = b) {\n"
            "        printf(\"Equal\\n\");\n"
            "    } else if (a < b) {\n"
            "        printf(\"Larger: %d\\n\", a);\n"
            "    } else {\n"
            "        printf(\"Larger: %d\\n\", b);\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int a, b;\n"
            "    scanf(\"%d %d\", &a, &b);\n\n"
            "    if (a == b) {\n"
            "        printf(\"Equal\\n\");\n"
            "    } else if (a < b) {\n"
            "        printf(\"Larger: %d\\n\", b);\n"
            "    } else {\n"
            "        printf(\"Larger: %d\\n\", a);\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "10 20", "expected": "Larger: 20", "hidden": False},
            {"input": "45 12", "expected": "Larger: 45", "hidden": False},
            {"input": "7 7", "expected": "Equal", "hidden": False},
            {"input": "-5 -2", "expected": "Larger: -2", "hidden": True},
            {"input": "100 100", "expected": "Equal", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 3,
        "title": "Leap Year Check",
        "difficulty": "Beginner",
        "points": 100,
        "category": "Conditionals & Logical Operators",
        "story": "The calendar synchronization unit misidentifies century years and fails to read input safely. Patch the leap year logic!",
        "description": "Determine whether a given year is a leap year and print Leap Year or Not a Leap Year.",
        "instructions": (
            "1. Fix `scanf(\"%d\", year);` by passing the address `&year`.\n"
            "2. Fix the leap year rule: a year is a leap year if `(year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)`.\n"
            "3. Fix the missing semicolon on the `Not a Leap Year` print statement.\n"
            "4. Print `Leap Year` or `Not a Leap Year`."
        ),
        "hints": [
            "`scanf(\"%d\", &year)` requires the `&` address-of operator before `year`.",
            "A year divisible by 4 is a leap year only if it is NOT divisible by 100 (`year % 100 != 0`), unless it is divisible by 400.",
            "Check the `else` block for a missing semicolon `;`."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int year;\n"
            "    scanf(\"%d\", year);\n\n"
            "    if ((year % 4 == 0 && year % 100 == 0) || year % 400 == 0) {\n"
            "        printf(\"Leap Year\\n\");\n"
            "    } else {\n"
            "        printf(\"Not a Leap Year\\n\")\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int year;\n"
            "    scanf(\"%d\", &year);\n\n"
            "    if ((year % 4 == 0 && year % 100 != 0) || year % 400 == 0) {\n"
            "        printf(\"Leap Year\\n\");\n"
            "    } else {\n"
            "        printf(\"Not a Leap Year\\n\");\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "2024", "expected": "Leap Year", "hidden": False},
            {"input": "2023", "expected": "Not a Leap Year", "hidden": False},
            {"input": "2000", "expected": "Leap Year", "hidden": False},
            {"input": "1900", "expected": "Not a Leap Year", "hidden": False},
            {"input": "2020", "expected": "Leap Year", "hidden": True},
            {"input": "2100", "expected": "Not a Leap Year", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 4,
        "title": "The Sum Mission",
        "difficulty": "Beginner",
        "points": 100,
        "category": "For Loop & Arithmetic Operators",
        "story": "The accumulator subroutine produces garbage totals and skips the final term N. Repair the loop and sum variable!",
        "description": "Read a positive integer N, calculate the sum of natural numbers from 1 to N, and print Sum: <total>.",
        "instructions": (
            "1. Read integer `n` using `scanf(\"%d\", &n)`.\n"
            "2. Initialize `sum` to `0` before the loop.\n"
            "3. Ensure the `for` loop runs from `1` through `n` inclusive (`i <= n`).\n"
            "4. Add `i` (not `1`) to `sum` on each iteration and print `Sum: <sum>`."
        ),
        "hints": [
            "Uninitialized local variables in C contain garbage values. Set `int sum = 0;`.",
            "To include `n` in the sum, the loop condition must be `i <= n` instead of `i < n`.",
            "Inside the loop, add the loop counter `i` (`sum = sum + i;`), not `1`."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int n;\n"
            "    int sum;\n"
            "    scanf(\"%d\", &n);\n\n"
            "    for (int i = 1; i < n; i++) {\n"
            "        sum = sum + 1;\n"
            "    }\n\n"
            "    printf(\"Sum: %d\\n\", sum);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int n;\n"
            "    int sum = 0;\n"
            "    scanf(\"%d\", &n);\n\n"
            "    for (int i = 1; i <= n; i++) {\n"
            "        sum = sum + i;\n"
            "    }\n\n"
            "    printf(\"Sum: %d\\n\", sum);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "5", "expected": "Sum: 15", "hidden": False},
            {"input": "10", "expected": "Sum: 55", "hidden": False},
            {"input": "1", "expected": "Sum: 1", "hidden": False},
            {"input": "100", "expected": "Sum: 5050", "hidden": True},
            {"input": "3", "expected": "Sum: 6", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 5,
        "title": "Factorial Failure",
        "difficulty": "Beginner",
        "points": 100,
        "category": "Loops & Multiplication",
        "story": "The combinatorics engine always outputs zero or adds instead of multiplying! Fix the factorial computation loop.",
        "description": "Read a non-negative integer N, calculate its factorial, and print Factorial: <value>.",
        "instructions": (
            "1. Read non-negative integer `n`.\n"
            "2. Initialize `fact` to `1` (so `0! = 1` and multiplication does not stay at `0`).\n"
            "3. Loop from `1` to `n` inclusive (`i <= n`).\n"
            "4. Multiply `fact = fact * i;` instead of adding, then print `Factorial: <fact>`."
        ),
        "hints": [
            "Start `long long fact = 1;` because multiplying by `0` always gives `0` (and `0! = 1`).",
            "Use `i <= n` in the `for` loop so `n` itself is multiplied.",
            "Replace `fact + i` with `fact * i`."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int n;\n"
            "    long long fact = 0;\n"
            "    scanf(\"%d\", &n);\n\n"
            "    for (int i = 1; i < n; i++) {\n"
            "        fact = fact + i;\n"
            "    }\n\n"
            "    printf(\"Factorial: %lld\\n\", fact);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int n;\n"
            "    long long fact = 1;\n"
            "    scanf(\"%d\", &n);\n\n"
            "    for (int i = 1; i <= n; i++) {\n"
            "        fact = fact * i;\n"
            "    }\n\n"
            "    printf(\"Factorial: %lld\\n\", fact);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "5", "expected": "Factorial: 120", "hidden": False},
            {"input": "4", "expected": "Factorial: 24", "hidden": False},
            {"input": "0", "expected": "Factorial: 1", "hidden": False},
            {"input": "1", "expected": "Factorial: 1", "hidden": True},
            {"input": "6", "expected": "Factorial: 720", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 6,
        "title": "Digit Sum Puzzle",
        "difficulty": "Beginner",
        "points": 100,
        "category": "While Loop, Modulus & Division",
        "story": "The checksum verifier mixes up quotient and remainder operators when summing digits. Fix the while loop!",
        "description": "Read a positive integer, calculate the sum of all its digits, and print Digit Sum: <sum>.",
        "instructions": (
            "1. Read a positive integer `n`.\n"
            "2. Initialize `sum` to `0`.\n"
            "3. Inside `while (n > 0)`, extract the last digit using `n % 10` and remove it using `n = n / 10`.\n"
            "4. Print `Digit Sum: <sum>`."
        ),
        "hints": [
            "Initialize `int sum = 0;` instead of `1`.",
            "The last digit of `n` is obtained with the modulus operator `n % 10` (not `n / 10`).",
            "To drop the last digit from `n`, use integer division `n = n / 10;` (not `n % 10`)."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int n;\n"
            "    int sum = 1;\n"
            "    scanf(\"%d\", &n);\n\n"
            "    while (n > 0) {\n"
            "        int digit = n / 10;\n"
            "        sum += digit;\n"
            "        n = n % 10;\n"
            "    }\n\n"
            "    printf(\"Digit Sum: %d\\n\", sum);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int n;\n"
            "    int sum = 0;\n"
            "    scanf(\"%d\", &n);\n\n"
            "    while (n > 0) {\n"
            "        int digit = n % 10;\n"
            "        sum += digit;\n"
            "        n = n / 10;\n"
            "    }\n\n"
            "    printf(\"Digit Sum: %d\\n\", sum);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "123", "expected": "Digit Sum: 6", "hidden": False},
            {"input": "4567", "expected": "Digit Sum: 22", "hidden": False},
            {"input": "9", "expected": "Digit Sum: 9", "hidden": False},
            {"input": "1005", "expected": "Digit Sum: 6", "hidden": True},
            {"input": "999", "expected": "Digit Sum: 27", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 7,
        "title": "Reverse the Code",
        "difficulty": "Beginner",
        "points": 100,
        "category": "While Loop, Modulus & Division",
        "story": "The numeric cipher inverter never enters its loop and fails to shift digits properly. Restore the number reversal algorithm!",
        "description": "Read a positive integer, reverse its digits, and print Reverse: <reversed>.",
        "instructions": (
            "1. Read a positive integer `n`.\n"
            "2. Fix the loop condition so it runs `while (n > 0)`.\n"
            "3. Shift previous digits left when building `rev`: `rev = rev * 10 + digit;`.\n"
            "4. Reduce `n` with `n = n / 10;` and print `Reverse: <rev>`."
        ),
        "hints": [
            "For positive integers, the loop should run `while (n > 0)`, not `while (n < 0)`.",
            "To append a digit to `rev`, multiply `rev` by `10` first: `rev = rev * 10 + digit;`.",
            "Divide `n` by `10` (`n = n / 10;`) instead of subtracting `10`."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int n;\n"
            "    int rev = 0;\n"
            "    scanf(\"%d\", &n);\n\n"
            "    while (n < 0) {\n"
            "        int digit = n % 10;\n"
            "        rev = rev + digit;\n"
            "        n = n - 10;\n"
            "    }\n\n"
            "    printf(\"Reverse: %d\\n\", rev);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int n;\n"
            "    int rev = 0;\n"
            "    scanf(\"%d\", &n);\n\n"
            "    while (n > 0) {\n"
            "        int digit = n % 10;\n"
            "        rev = rev * 10 + digit;\n"
            "        n = n / 10;\n"
            "    }\n\n"
            "    printf(\"Reverse: %d\\n\", rev);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "1234", "expected": "Reverse: 4321", "hidden": False},
            {"input": "567", "expected": "Reverse: 765", "hidden": False},
            {"input": "120", "expected": "Reverse: 21", "hidden": False},
            {"input": "900", "expected": "Reverse: 9", "hidden": True},
            {"input": "81", "expected": "Reverse: 18", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 8,
        "title": "Vowel Hunter",
        "difficulty": "Beginner",
        "points": 100,
        "category": "Characters & If-Else / Switch",
        "story": "The character scanner reads letters with the wrong specifier and rejects uppercase vowels!",
        "description": "Read an English alphabet character, check whether it is a vowel or consonant, and print Vowel or Consonant.",
        "instructions": (
            "1. Fix `scanf(\"%d\", &ch);` to read a character using `scanf(\" %c\", &ch);`.\n"
            "2. Use logical OR (`||`) instead of logical AND (`&&`) when matching vowels.\n"
            "3. Include both lowercase (`a, e, i, o, u`) and uppercase (`A, E, I, O, U`) vowels.\n"
            "4. Print `Vowel` or `Consonant`."
        ),
        "hints": [
            "Use `%c` (with a leading space `\" %c\"` to skip whitespace) when reading into a `char` variable.",
            "A character matches any vowel using `||` (logical OR), not `&&` (logical AND).",
            "Remember to check uppercase vowels `'A'`, `'E'`, `'I'`, `'O'`, `'U'` as well as lowercase."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    char ch;\n"
            "    scanf(\"%d\", &ch);\n\n"
            "    if (ch == 'a' && ch == 'e' && ch == 'i' && ch == 'o' && ch == 'u') {\n"
            "        printf(\"Vowel\\n\");\n"
            "    } else {\n"
            "        printf(\"Consonant\\n\");\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    char ch;\n"
            "    scanf(\" %c\", &ch);\n\n"
            "    if (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u' ||\n"
            "        ch == 'A' || ch == 'E' || ch == 'I' || ch == 'O' || ch == 'U') {\n"
            "        printf(\"Vowel\\n\");\n"
            "    } else {\n"
            "        printf(\"Consonant\\n\");\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "a", "expected": "Vowel", "hidden": False},
            {"input": "E", "expected": "Vowel", "hidden": False},
            {"input": "b", "expected": "Consonant", "hidden": False},
            {"input": "u", "expected": "Vowel", "hidden": True},
            {"input": "Z", "expected": "Consonant", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 9,
        "title": "Array Minimum Hunt",
        "difficulty": "Beginner",
        "points": 100,
        "category": "One-Dimensional Arrays & Loops",
        "story": "The telemetry sensor array reports zero as the minimum and misses the last element in the array!",
        "description": "Read five integers into an array, find the smallest number among them, and print Smallest: <min>.",
        "instructions": (
            "1. Read 5 integers into `int arr[5]`.\n"
            "2. Initialize `min` to `arr[0]` instead of `0`.\n"
            "3. Check all 5 elements (`i < 5`), not just `i < 4`.\n"
            "4. Update `min` when `arr[i] < min` (not `>`) and print `Smallest: <min>`."
        ),
        "hints": [
            "Initializing `min = 0` fails when all array elements are positive! Start with `int min = arr[0];`.",
            "Loop with `i < 5` so the 5th element (`arr[4]`) is also checked.",
            "To find the smallest value, compare `if (arr[i] < min)` instead of `>`."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int arr[5];\n"
            "    for (int i = 0; i < 5; i++) {\n"
            "        scanf(\"%d\", &arr[i]);\n"
            "    }\n\n"
            "    int min = 0;\n"
            "    for (int i = 0; i < 4; i++) {\n"
            "        if (arr[i] > min) {\n"
            "            min = arr[i];\n"
            "        }\n"
            "    }\n\n"
            "    printf(\"Smallest: %d\\n\", min);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int arr[5];\n"
            "    for (int i = 0; i < 5; i++) {\n"
            "        scanf(\"%d\", &arr[i]);\n"
            "    }\n\n"
            "    int min = arr[0];\n"
            "    for (int i = 1; i < 5; i++) {\n"
            "        if (arr[i] < min) {\n"
            "            min = arr[i];\n"
            "        }\n"
            "    }\n\n"
            "    printf(\"Smallest: %d\\n\", min);\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "8 3 9 1 5", "expected": "Smallest: 1", "hidden": False},
            {"input": "10 20 30 40 50", "expected": "Smallest: 10", "hidden": False},
            {"input": "-2 5 0 7 3", "expected": "Smallest: -2", "hidden": False},
            {"input": "99 42 15 15 70", "expected": "Smallest: 15", "hidden": True},
            {"input": "-10 -20 -5 -1 -30", "expected": "Smallest: -30", "hidden": True}
        ],
        "function_name": "main"
    },
    {
        "id": 10,
        "title": "The Pass or Fail Mission",
        "difficulty": "Beginner",
        "points": 100,
        "category": "Arrays, Loops & If-Else",
        "story": "The final cadet evaluation system reads out-of-bounds array indices, truncates decimal averages, and fails students scoring exactly 40.00!",
        "description": "Accept marks for three subjects, calculate their average to two decimal places, and print Average: <avg> followed by Pass if average is at least 40, or Fail otherwise.",
        "instructions": (
            "1. Read 3 integer marks into `int marks[3]`.\n"
            "2. Fix the summation loop to use 0-based indexing (`for (int i = 0; i < 3; i++)`).\n"
            "3. Use floating-point division `(float)sum / 3` when calculating `avg`.\n"
            "4. Check `avg >= 40` (at least 40) for `Pass` and print:\n"
            "   Average: <avg to 2 decimal places>\n"
            "   Pass (or Fail)"
        ),
        "hints": [
            "C arrays are 0-indexed: `marks[0]`, `marks[1]`, `marks[2]`. Loop from `i = 0` with `i < 3`.",
            "Dividing `sum / 3` with two integers drops the fractional part. Use `(float)sum / 3`.",
            "A student passes if their average is AT LEAST 40, so use `avg >= 40` instead of `avg > 40`."
        ],
        "starter_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int marks[3];\n"
            "    int sum = 0;\n\n"
            "    for (int i = 0; i < 3; i++) {\n"
            "        scanf(\"%d\", &marks[i]);\n"
            "    }\n\n"
            "    for (int i = 1; i <= 3; i++) {\n"
            "        sum += marks[i];\n"
            "    }\n\n"
            "    float avg = sum / 3;\n"
            "    printf(\"Average: %.2f\\n\", avg);\n\n"
            "    if (avg > 40) {\n"
            "        printf(\"Pass\\n\");\n"
            "    } else {\n"
            "        printf(\"Fail\\n\");\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "solution_code": (
            "#include <stdio.h>\n\n"
            "int main() {\n"
            "    int marks[3];\n"
            "    int sum = 0;\n\n"
            "    for (int i = 0; i < 3; i++) {\n"
            "        scanf(\"%d\", &marks[i]);\n"
            "    }\n\n"
            "    for (int i = 0; i < 3; i++) {\n"
            "        sum += marks[i];\n"
            "    }\n\n"
            "    float avg = (float)sum / 3;\n"
            "    printf(\"Average: %.2f\\n\", avg);\n\n"
            "    if (avg >= 40) {\n"
            "        printf(\"Pass\\n\");\n"
            "    } else {\n"
            "        printf(\"Fail\\n\");\n"
            "    }\n\n"
            "    return 0;\n"
            "}\n"
        ),
        "test_cases": [
            {"input": "60 70 80", "expected": "Average: 70.00\nPass", "hidden": False},
            {"input": "30 40 50", "expected": "Average: 40.00\nPass", "hidden": False},
            {"input": "20 30 25", "expected": "Average: 25.00\nFail", "hidden": False},
            {"input": "40 40 39", "expected": "Average: 39.67\nFail", "hidden": True},
            {"input": "100 95 85", "expected": "Average: 93.33\nPass", "hidden": True}
        ],
        "function_name": "main"
    }
]
