"""Week 1 Environment & Baseline Check — Atlassian Codegeist
Covers Domain 3 OS/file/CLI basics + Challenge 5 conditional & loop checks.
"""

import os
import platform
import sys


def print_system_baseline() -> None:
    print("=== System & Environment Baseline ===")
    print(f"OS / Platform : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python Version: {sys.version.split()[0]}")
    print(f"CPU Count     : {os.cpu_count()}")
    print(f"Current Dir   : {os.getcwd()}")
    entries = sorted(os.listdir("."))
    print(f"Dir Entries   : {entries}")


def count_vowels(text: str) -> int:
    return sum(1 for ch in text.lower() if ch in "aeiou")


def is_palindrome(text: str) -> bool:
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def sum_even(limit: int) -> int:
    return sum(x for x in range(2, limit + 1, 2))


def celsius_to_fahrenheit(c: float) -> float:
    return round((c * 9 / 5) + 32, 2)


def classify_http_status(code: int) -> str:
    if 200 <= code < 300:
        return "Success"
    if 300 <= code < 400:
        return "Redirection"
    if 400 <= code < 500:
        return "Client Error"
    if 500 <= code < 600:
        return "Server Error"
    return "Other"


def run_checks() -> None:
    print_system_baseline()

    print("\n=== Five Baseline Logic Checks ===")
    print("1. Vowel count ('Codegeist')     :", count_vowels("Codegeist"))
    print("2. Palindrome ('Level')          :", is_palindrome("Level"))
    print("3. Sum of evens <= 20            :", sum_even(20))
    print("4. 25 C to Fahrenheit            :", celsius_to_fahrenheit(25))
    print("5. HTTP 200 / 404 classification :", classify_http_status(200), "/", classify_http_status(404))

    assert count_vowels("Codegeist") == 4
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert sum_even(10) == 30
    assert celsius_to_fahrenheit(0) == 32.0
    assert classify_http_status(201) == "Success"
    assert classify_http_status(503) == "Server Error"
    print("\nAll baseline checks PASSED.")


if __name__ == "__main__":
    run_checks()
