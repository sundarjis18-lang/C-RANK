import { Challenge, LeaderboardEntry, User } from '../types';

const RAW_CHALLENGES = [
  {
    id: 1,
    title: "Number Detective",
    difficulty: "Beginner" as const,
    points: 100,
    category: "If-Else Conditions",
    story: "The number classification sensor is reporting zero as positive and failing to compile on the final line. Debug the conditional branches!",
    description: "Identify whether an integer entered by the user is positive, negative, or zero, and print Positive, Negative, or Zero.",
    instructions: "1. Read an integer `num` using `scanf(\"%d\", &num)`.\n2. Fix the `if` condition so `0` is not treated as positive (`>` instead of `>=`).\n3. Fix the `else if` condition to check `num < 0` for Negative.\n4. Fix the missing semicolon on the `Zero` output line.",
    hints: [
      "Zero is neither positive nor negative, so positive numbers must satisfy `num > 0` (not `num >= 0`).",
      "Check the second condition: negative numbers satisfy `num < 0`.",
      "Every `printf(...)` statement in C must end with a semicolon `;`."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int num;
    scanf("%d", &num);

    if (num >= 0) {
        printf("Positive\\n");
    } else if (num > 0) {
        printf("Negative\\n");
    } else {
        printf("Zero\\n")
    }

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "15", expected: "Positive", hidden: false },
      { input: "-8", expected: "Negative", hidden: false },
      { input: "0", expected: "Zero", hidden: false },
      { input: "-1", expected: "Negative", hidden: true },
      { input: "100", expected: "Positive", hidden: true }
    ],
    is_unlocked: true,
    is_completed: false
  },
  {
    id: 2,
    title: "The Bigger Winner",
    difficulty: "Beginner" as const,
    points: 100,
    category: "Relational Operators & If-Else",
    story: "The arena scoreboard comparator is overwriting values instead of comparing them and printing the wrong winner!",
    description: "Compare two integers entered by the user and print Larger: <number>, or Equal if both numbers are equal.",
    instructions: "1. Read two integers `a` and `b` using `scanf(\"%d %d\", &a, &b)`.\n2. Fix the equality check in `if (a = b)` (`==` instead of `=`).\n3. Fix which variable is printed when `a < b` vs when `a > b`.\n4. Print `Equal` when both are equal, or `Larger: <value>` otherwise.",
    hints: [
      "In C, `a = b` assigns `b` to `a`. Use `a == b` to compare them.",
      "When `a < b` is true, `b` is the larger number, so print `b`.",
      "In the `else` branch (`a > b`), print `a` as the larger number."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int a, b;
    scanf("%d %d", &a, &b);

    if (a = b) {
        printf("Equal\\n");
    } else if (a < b) {
        printf("Larger: %d\\n", a);
    } else {
        printf("Larger: %d\\n", b);
    }

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "10 20", expected: "Larger: 20", hidden: false },
      { input: "45 12", expected: "Larger: 45", hidden: false },
      { input: "7 7", expected: "Equal", hidden: false },
      { input: "-5 -2", expected: "Larger: -2", hidden: true },
      { input: "100 100", expected: "Equal", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  },
  {
    id: 3,
    title: "Leap Year Check",
    difficulty: "Beginner" as const,
    points: 100,
    category: "Conditionals & Logical Operators",
    story: "The calendar synchronization unit misidentifies century years and fails to read input safely. Patch the leap year logic!",
    description: "Determine whether a given year is a leap year and print Leap Year or Not a Leap Year.",
    instructions: "1. Fix `scanf(\"%d\", year);` by passing the address `&year`.\n2. Fix the leap year rule: `(year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)`.\n3. Fix the missing semicolon on the `Not a Leap Year` print statement.\n4. Print `Leap Year` or `Not a Leap Year`.",
    hints: [
      "`scanf(\"%d\", &year)` requires the `&` address-of operator before `year`.",
      "A year divisible by 4 is a leap year only if it is NOT divisible by 100 (`year % 100 != 0`), unless it is divisible by 400.",
      "Check the `else` block for a missing semicolon `;`."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int year;
    scanf("%d", year);

    if ((year % 4 == 0 && year % 100 == 0) || year % 400 == 0) {
        printf("Leap Year\\n");
    } else {
        printf("Not a Leap Year\\n")
    }

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "2024", expected: "Leap Year", hidden: false },
      { input: "2023", expected: "Not a Leap Year", hidden: false },
      { input: "2000", expected: "Leap Year", hidden: false },
      { input: "1900", expected: "Not a Leap Year", hidden: false },
      { input: "2020", expected: "Leap Year", hidden: true },
      { input: "2100", expected: "Not a Leap Year", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  },
  {
    id: 4,
    title: "The Sum Mission",
    difficulty: "Beginner" as const,
    points: 100,
    category: "For Loop & Arithmetic Operators",
    story: "The accumulator subroutine produces garbage totals and skips the final term N. Repair the loop and sum variable!",
    description: "Read a positive integer N, calculate the sum of natural numbers from 1 to N, and print Sum: <total>.",
    instructions: "1. Read integer `n` using `scanf(\"%d\", &n)`.\n2. Initialize `sum` to `0` before the loop.\n3. Ensure the `for` loop runs from `1` through `n` inclusive (`i <= n`).\n4. Add `i` (not `1`) to `sum` on each iteration and print `Sum: <sum>`.",
    hints: [
      "Uninitialized local variables in C contain garbage values. Set `int sum = 0;`.",
      "To include `n` in the sum, the loop condition must be `i <= n` instead of `i < n`.",
      "Inside the loop, add the loop counter `i` (`sum = sum + i;`), not `1`."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int n;
    int sum;
    scanf("%d", &n);

    for (int i = 1; i < n; i++) {
        sum = sum + 1;
    }

    printf("Sum: %d\\n", sum);

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "5", expected: "Sum: 15", hidden: false },
      { input: "10", expected: "Sum: 55", hidden: false },
      { input: "1", expected: "Sum: 1", hidden: false },
      { input: "100", expected: "Sum: 5050", hidden: true },
      { input: "3", expected: "Sum: 6", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  },
  {
    id: 5,
    title: "Factorial Failure",
    difficulty: "Beginner" as const,
    points: 100,
    category: "Loops & Multiplication",
    story: "The combinatorics engine always outputs zero or adds instead of multiplying! Fix the factorial computation loop.",
    description: "Read a non-negative integer N, calculate its factorial, and print Factorial: <value>.",
    instructions: "1. Read non-negative integer `n`.\n2. Initialize `fact` to `1` (so `0! = 1` and multiplication does not stay at `0`).\n3. Loop from `1` to `n` inclusive (`i <= n`).\n4. Multiply `fact = fact * i;` instead of adding, then print `Factorial: <fact>`.",
    hints: [
      "Start `long long fact = 1;` because multiplying by `0` always gives `0` (and `0! = 1`).",
      "Use `i <= n` in the `for` loop so `n` itself is multiplied.",
      "Replace `fact + i` with `fact * i`."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int n;
    long long fact = 0;
    scanf("%d", &n);

    for (int i = 1; i < n; i++) {
        fact = fact + i;
    }

    printf("Factorial: %lld\\n", fact);

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "5", expected: "Factorial: 120", hidden: false },
      { input: "4", expected: "Factorial: 24", hidden: false },
      { input: "0", expected: "Factorial: 1", hidden: false },
      { input: "1", expected: "Factorial: 1", hidden: true },
      { input: "6", expected: "Factorial: 720", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  },
  {
    id: 6,
    title: "Digit Sum Puzzle",
    difficulty: "Beginner" as const,
    points: 100,
    category: "While Loop, Modulus & Division",
    story: "The checksum verifier mixes up quotient and remainder operators when summing digits. Fix the while loop!",
    description: "Read a positive integer, calculate the sum of all its digits, and print Digit Sum: <sum>.",
    instructions: "1. Read a positive integer `n`.\n2. Initialize `sum` to `0`.\n3. Inside `while (n > 0)`, extract the last digit using `n % 10` and remove it using `n = n / 10`.\n4. Print `Digit Sum: <sum>`.",
    hints: [
      "Initialize `int sum = 0;` instead of `1`.",
      "The last digit of `n` is obtained with the modulus operator `n % 10` (not `n / 10`).",
      "To drop the last digit from `n`, use integer division `n = n / 10;` (not `n % 10`)."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int n;
    int sum = 1;
    scanf("%d", &n);

    while (n > 0) {
        int digit = n / 10;
        sum += digit;
        n = n % 10;
    }

    printf("Digit Sum: %d\\n", sum);

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "123", expected: "Digit Sum: 6", hidden: false },
      { input: "4567", expected: "Digit Sum: 22", hidden: false },
      { input: "9", expected: "Digit Sum: 9", hidden: false },
      { input: "1005", expected: "Digit Sum: 6", hidden: true },
      { input: "999", expected: "Digit Sum: 27", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  },
  {
    id: 7,
    title: "Reverse the Code",
    difficulty: "Beginner" as const,
    points: 100,
    category: "While Loop, Modulus & Division",
    story: "The numeric cipher inverter never enters its loop and fails to shift digits properly. Restore the number reversal algorithm!",
    description: "Read a positive integer, reverse its digits, and print Reverse: <reversed>.",
    instructions: "1. Read a positive integer `n`.\n2. Fix the loop condition so it runs `while (n > 0)`.\n3. Shift previous digits left when building `rev`: `rev = rev * 10 + digit;`.\n4. Reduce `n` with `n = n / 10;` and print `Reverse: <rev>`.",
    hints: [
      "For positive integers, the loop should run `while (n > 0)`, not `while (n < 0)`.",
      "To append a digit to `rev`, multiply `rev` by `10` first: `rev = rev * 10 + digit;`.",
      "Divide `n` by `10` (`n = n / 10;`) instead of subtracting `10`."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int n;
    int rev = 0;
    scanf("%d", &n);

    while (n < 0) {
        int digit = n % 10;
        rev = rev + digit;
        n = n - 10;
    }

    printf("Reverse: %d\\n", rev);

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "1234", expected: "Reverse: 4321", hidden: false },
      { input: "567", expected: "Reverse: 765", hidden: false },
      { input: "120", expected: "Reverse: 21", hidden: false },
      { input: "900", expected: "Reverse: 9", hidden: true },
      { input: "81", expected: "Reverse: 18", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  },
  {
    id: 8,
    title: "Vowel Hunter",
    difficulty: "Beginner" as const,
    points: 100,
    category: "Characters & If-Else / Switch",
    story: "The character scanner reads letters with the wrong specifier and rejects uppercase vowels!",
    description: "Read an English alphabet character, check whether it is a vowel or consonant, and print Vowel or Consonant.",
    instructions: "1. Fix `scanf(\"%d\", &ch);` to read a character using `scanf(\" %c\", &ch);`.\n2. Use logical OR (`||`) instead of logical AND (`&&`) when matching vowels.\n3. Include both lowercase (`a, e, i, o, u`) and uppercase (`A, E, I, O, U`) vowels.\n4. Print `Vowel` or `Consonant`.",
    hints: [
      "Use `%c` (with a leading space `\" %c\"` to skip whitespace) when reading into a `char` variable.",
      "A character matches any vowel using `||` (logical OR), not `&&` (logical AND).",
      "Remember to check uppercase vowels `'A'`, `'E'`, `'I'`, `'O'`, `'U'` as well as lowercase."
    ],
    starter_code: `#include <stdio.h>

int main() {
    char ch;
    scanf("%d", &ch);

    if (ch == 'a' && ch == 'e' && ch == 'i' && ch == 'o' && ch == 'u') {
        printf("Vowel\\n");
    } else {
        printf("Consonant\\n");
    }

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "a", expected: "Vowel", hidden: false },
      { input: "E", expected: "Vowel", hidden: false },
      { input: "b", expected: "Consonant", hidden: false },
      { input: "u", expected: "Vowel", hidden: true },
      { input: "Z", expected: "Consonant", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  },
  {
    id: 9,
    title: "Array Minimum Hunt",
    difficulty: "Beginner" as const,
    points: 100,
    category: "One-Dimensional Arrays & Loops",
    story: "The telemetry sensor array reports zero as the minimum and misses the last element in the array!",
    description: "Read five integers into an array, find the smallest number among them, and print Smallest: <min>.",
    instructions: "1. Read 5 integers into `int arr[5]`.\n2. Initialize `min` to `arr[0]` instead of `0`.\n3. Check all 5 elements (`i < 5`), not just `i < 4`.\n4. Update `min` when `arr[i] < min` (not `>`) and print `Smallest: <min>`.",
    hints: [
      "Initializing `min = 0` fails when all array elements are positive! Start with `int min = arr[0];`.",
      "Loop with `i < 5` so the 5th element (`arr[4]`) is also checked.",
      "To find the smallest value, compare `if (arr[i] < min)` instead of `>`."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int arr[5];
    for (int i = 0; i < 5; i++) {
        scanf("%d", &arr[i]);
    }

    int min = 0;
    for (int i = 0; i < 4; i++) {
        if (arr[i] > min) {
            min = arr[i];
        }
    }

    printf("Smallest: %d\\n", min);

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "8 3 9 1 5", expected: "Smallest: 1", hidden: false },
      { input: "10 20 30 40 50", expected: "Smallest: 10", hidden: false },
      { input: "-2 5 0 7 3", expected: "Smallest: -2", hidden: false },
      { input: "99 42 15 15 70", expected: "Smallest: 15", hidden: true },
      { input: "-10 -20 -5 -1 -30", expected: "Smallest: -30", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  },
  {
    id: 10,
    title: "The Pass or Fail Mission",
    difficulty: "Beginner" as const,
    points: 100,
    category: "Arrays, Loops & If-Else",
    story: "The final cadet evaluation system reads out-of-bounds array indices, truncates decimal averages, and fails students scoring exactly 40.00!",
    description: "Accept marks for three subjects, calculate their average to two decimal places, and print Average: <avg> followed by Pass if average is at least 40, or Fail otherwise.",
    instructions: "1. Read 3 integer marks into `int marks[3]`.\n2. Fix the summation loop to use 0-based indexing (`for (int i = 0; i < 3; i++)`).\n3. Use floating-point division `(float)sum / 3` when calculating `avg`.\n4. Check `avg >= 40` (at least 40) for `Pass` and print Average and Pass/Fail.",
    hints: [
      "C arrays are 0-indexed: `marks[0]`, `marks[1]`, `marks[2]`. Loop from `i = 0` with `i < 3`.",
      "Dividing `sum / 3` with two integers drops the fractional part. Use `(float)sum / 3`.",
      "A student passes if their average is AT LEAST 40, so use `avg >= 40` instead of `avg > 40`."
    ],
    starter_code: `#include <stdio.h>

int main() {
    int marks[3];
    int sum = 0;

    for (int i = 0; i < 3; i++) {
        scanf("%d", &marks[i]);
    }

    for (int i = 1; i <= 3; i++) {
        sum += marks[i];
    }

    float avg = sum / 3;
    printf("Average: %.2f\\n", avg);

    if (avg > 40) {
        printf("Pass\\n");
    } else {
        printf("Fail\\n");
    }

    return 0;
}
`,
    function_name: "main",
    test_cases: [
      { input: "60 70 80", expected: "Average: 70.00\nPass", hidden: false },
      { input: "30 40 50", expected: "Average: 40.00\nPass", hidden: false },
      { input: "20 30 25", expected: "Average: 25.00\nFail", hidden: false },
      { input: "40 40 39", expected: "Average: 39.67\nFail", hidden: true },
      { input: "100 95 85", expected: "Average: 93.33\nPass", hidden: true }
    ],
    is_unlocked: false,
    is_completed: false
  }
];

// Normalize and guarantee all 10 challenges have complete, valid structures
export const INITIAL_CHALLENGES: Challenge[] = RAW_CHALLENGES.map(ch => ({
  ...ch,
  starter_code: ch.starter_code,
  starterCode: ch.starter_code,
  test_cases: ch.test_cases,
  testCases: ch.test_cases,
  hints: Array.isArray(ch.hints) ? ch.hints : [],
  expectedOutput: ch.test_cases[0]?.expected || 'Verified Output',
  expected_output: ch.test_cases[0]?.expected || 'Verified Output',
  functionName: ch.function_name,
  isUnlocked: ch.is_unlocked,
  isCompleted: ch.is_completed
}));

export const MOCK_USER: User = {
  id: 7,
  name: "Demo Student",
  email: "demo@pyrank.edu",
  reg_number: "RA2111003010142",
  avatar: "classic",
  points: 100,
  completed_challenges: [1],
  time_spent_seconds: 480,
  role: "student"
};

export const MOCK_LEADERBOARD: LeaderboardEntry[] = [
  {
    rank: 1,
    id: 1,
    name: "Student Alpha",
    masked_reg: "RA21••••0255",
    avatar: "miles",
    points: 1000,
    completed_count: 10,
    completion_time: "39m 00s",
    time_seconds: 2340
  },
  {
    rank: 2,
    id: 2,
    name: "Student Beta",
    masked_reg: "RA21••••0389",
    avatar: "gwen",
    points: 900,
    completed_count: 9,
    completion_time: "52m 00s",
    time_seconds: 3120
  },
  {
    rank: 3,
    id: 3,
    name: "Student Gamma",
    masked_reg: "RA21••••0411",
    avatar: "spider-2099",
    points: 800,
    completed_count: 8,
    completion_time: "64m 50s",
    time_seconds: 3890
  },
  {
    rank: 4,
    id: 4,
    name: "Student Delta",
    masked_reg: "RA21••••0530",
    avatar: "spider-india",
    points: 600,
    completed_count: 6,
    completion_time: "46m 40s",
    time_seconds: 2800
  },
  {
    rank: 5,
    id: 5,
    name: "Student Epsilon",
    masked_reg: "RA21••••0672",
    avatar: "spider-punk",
    points: 500,
    completed_count: 5,
    completion_time: "32m 30s",
    time_seconds: 1950
  },
  {
    rank: 6,
    id: 6,
    name: "Student Zeta",
    masked_reg: "RA21••••0788",
    avatar: "peni",
    points: 400,
    completed_count: 4,
    completion_time: "23m 40s",
    time_seconds: 1420
  },
  {
    rank: 7,
    id: 7,
    name: "Demo Student",
    masked_reg: "RA21••••0142",
    avatar: "classic",
    points: 100,
    completed_count: 1,
    completion_time: "08m 00s",
    time_seconds: 480
  }
];

export const PLAYER_AVATARS: Record<string, { label: string; badge: string; color: string }> = {
  classic: { label: "Classic (Blue)", badge: "Level A", color: "#F52245" },
  miles: { label: "Miles (Standard)", badge: "Level B", color: "#E11D48" },
  gwen: { label: "Gwen", badge: "Level C", color: "#EC4899" },
  "spider-2099": { label: "Student Gamma", badge: "Level D", color: "#087CFF" },
  "spider-punk": { label: "Student Epsilon", badge: "Level E", color: "#8B35FF" },
  "spider-india": { label: "Student Delta", badge: "Level F", color: "#F59E0B" },
  peni: { label: "Student Zeta", badge: "Level G", color: "#10B981" },
  symbiote: { label: "Admin", badge: "Admin", color: "#64748B" }
};
