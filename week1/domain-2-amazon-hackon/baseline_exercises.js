/**
 * Week 1 Baseline Assessment — Domain 2: Software Development & Cloud Technologies
 * Challenge 39: HackOn With Amazon (Amazon)
 *
 * Covers:
 * - Day 3: Variables, data types, and formatted output
 * - Day 4: Five conditional and loop exercises with assertions
 */

const assert = require("assert");

// Day 3: Variables, data types & output
function showDataTypes() {
  const studentName = "Pavithran S";
  const year = 2;
  const sampleScore = 90.5;
  const gitReady = true;
  const stack = ["JavaScript", "Java", "React", "Node.js"];

  console.log("=== Day 3: Variables & Data Types ===");
  console.log({
    studentName: `${studentName} (${typeof studentName})`,
    year: `${year} (${typeof year})`,
    sampleScore: `${sampleScore} (${typeof sampleScore})`,
    gitReady: `${gitReady} (${typeof gitReady})`,
    stack: `${JSON.stringify(stack)} (Array=${Array.isArray(stack)})`,
  });
}

// Exercise 1: FizzBuzz sequence up to n
function fizzBuzz(n) {
  const result = [];
  for (let i = 1; i <= n; i++) {
    if (i % 15 === 0) result.push("FizzBuzz");
    else if (i % 3 === 0) result.push("Fizz");
    else if (i % 5 === 0) result.push("Buzz");
    else result.push(String(i));
  }
  return result;
}

// Exercise 2: Largest of three numbers using conditionals
function maxOfThree(a, b, c) {
  if (a >= b && a >= c) return a;
  if (b >= a && b >= c) return b;
  return c;
}

// Exercise 3: Sum of digits using a while loop
function sumOfDigits(num) {
  let n = Math.abs(Math.trunc(num));
  let sum = 0;
  while (n > 0) {
    sum += n % 10;
    n = Math.floor(n / 10);
  }
  return sum;
}

// Exercise 4: Reverse a string using a loop
function reverseString(str) {
  let reversed = "";
  for (let i = str.length - 1; i >= 0; i--) {
    reversed += str[i];
  }
  return reversed;
}

// Exercise 5: Leap year check using boolean conditionals
function isLeapYear(year) {
  return (year % 4 === 0 && year % 100 !== 0) || year % 400 === 0;
}

function main() {
  showDataTypes();

  console.log("\n=== Day 4: Five Conditional & Loop Exercises ===");
  console.log("1. FizzBuzz(15)         :", fizzBuzz(15).join(", "));
  console.log("2. maxOfThree(14, 29, 8):", maxOfThree(14, 29, 8));
  console.log("3. sumOfDigits(737625)  :", sumOfDigits(737625));
  console.log("4. reverseString('BIT') :", reverseString("BIT"));
  console.log("5. isLeapYear(2024/2026):", isLeapYear(2024), "/", isLeapYear(2026));

  // Self-checks
  assert.strictEqual(fizzBuzz(15)[14], "FizzBuzz");
  assert.strictEqual(maxOfThree(14, 29, 8), 29);
  assert.strictEqual(sumOfDigits(737625), 30);
  assert.strictEqual(reverseString("HackOn"), "nOkcaH");
  assert.strictEqual(isLeapYear(2024), true);
  assert.strictEqual(isLeapYear(1900), false);
  assert.strictEqual(isLeapYear(2000), true);
  console.log("\nAll baseline self-tests PASSED.");
}

main();
