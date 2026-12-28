"""Week 1 Baseline Assessment — Domain 1: AI & Data Intelligence
Challenge 32: Google Cloud AI Hackathon (Evonence)

Covers:
- Day 3: Variables, data types, and input/output
- Day 4: Five conditional and loop exercises
"""

import sys


def day3_variables_and_io(name: str, age: int, gpa: float, is_active: bool) -> dict:
    """Demonstrate core Python data types and formatted output."""
    summary = {
        "name": (name, type(name).__name__),
        "age": (age, type(age).__name__),
        "gpa": (gpa, type(gpa).__name__),
        "is_active": (is_active, type(is_active).__name__),
    }
    print("=== Day 3: Variables & Data Types ===")
    for key, (value, dtype) in summary.items():
        print(f"  {key:10s} = {value!r} ({dtype})")
    return summary


def exercise1_classify_number(n: int) -> str:
    """Exercise 1: Classify an integer as positive/negative/zero and even/odd."""
    sign = "positive" if n > 0 else ("negative" if n < 0 else "zero")
    parity = "even" if n % 2 == 0 else "odd"
    return f"{n} is {sign} and {parity}"


def exercise2_grade_calculator(score: float) -> str:
    """Exercise 2: Assign a letter grade based on a 0-100 score."""
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "A+"
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    if score >= 50:
        return "D"
    return "F"


def exercise3_factorial(n: int) -> int:
    """Exercise 3: Compute n! using a for loop."""
    if n < 0:
        raise ValueError("Factorial is undefined for negative integers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def exercise4_is_prime(n: int) -> bool:
    """Exercise 4: Check primality using trial division up to sqrt(n)."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def exercise5_fibonacci(count: int) -> list[int]:
    """Exercise 5: Generate the first `count` Fibonacci numbers."""
    if count <= 0:
        return []
    seq = [0]
    if count == 1:
        return seq
    seq.append(1)
    while len(seq) < count:
        seq.append(seq[-1] + seq[-2])
    return seq


def run_demo() -> None:
    """Run all Week 1 checks with clearly labeled sample demo inputs."""
    day3_variables_and_io("Demo Student", 20, 8.0, True)

    print("\n=== Day 4: Five Conditional & Loop Exercises ===")
    print("1. Classify -7 :", exercise1_classify_number(-7))
    print("2. Grade for 86:", exercise2_grade_calculator(86))
    print("3. Factorial(6):", exercise3_factorial(6))
    primes = [x for x in range(1, 31) if exercise4_is_prime(x)]
    print("4. Primes 1..30:", primes)
    print("5. Fibonacci(8):", exercise5_fibonacci(8))

    # Basic assertions as self-tests
    assert exercise1_classify_number(0) == "0 is zero and even"
    assert exercise2_grade_calculator(92) == "A+"
    assert exercise3_factorial(5) == 120
    assert exercise4_is_prime(29) is True
    assert exercise4_is_prime(25) is False
    assert exercise5_fibonacci(6) == [0, 1, 1, 2, 3, 5]
    print("\nAll baseline self-tests PASSED.")


def run_interactive() -> None:
    name = input("Enter your name: ").strip() or "Student"
    age = int(input("Enter your age: "))
    score = float(input("Enter a test score (0-100): "))
    n = int(input("Enter a non-negative integer for factorial/prime check: "))
    fib_count = int(input("How many Fibonacci terms to generate? "))

    day3_variables_and_io(name, age, score, True)
    print("\n=== Day 4 Results ===")
    print("1.", exercise1_classify_number(n))
    print("2. Grade:", exercise2_grade_calculator(score))
    print("3. Factorial:", exercise3_factorial(n))
    print("4. Is prime?:", exercise4_is_prime(n))
    print("5. Fibonacci:", exercise5_fibonacci(fib_count))


if __name__ == "__main__":
    if "--demo" in sys.argv:
        run_demo()
    else:
        run_interactive()
