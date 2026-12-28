# Week 1 Project Log & Baseline Record — Atlassian Codegeist

- **Student:** Pavithran S (`7376251CS329`)
- **Department / Year:** CSE / 2nd Year
- **Challenge:** Challenge 5 — Atlassian Codegeist (Atlassian)
- **Reporting Period:** 21.12.2026 – 29.12.2026 (Submission: 28.12.2026)

> **Domain Alignment Note:** In the master 100-challenge PDF (p. 6), *Atlassian Codegeist* is listed under **Domain 2 – Software Development & Cloud Technologies**. Because it appears in the **3rd column (Domain 3)** of the student's selection sheet, this log fulfills both Domain 3's Week 1 requirement (*project log + baseline results*) and Challenge 5's Week 1 requirement (*GitHub repository + baseline results*).

## Daily Progress Log (Days 1–5)

### Day 1 — Baseline Assessment (Computing, Digital Safety & Programming Logic)
- Reviewed core digital safety practices: credential hygiene, never committing API keys/tokens, using `.gitignore`, and verifying package sources.
- Assessed baseline readiness across OS/file handling, command-line workflows, Git version control, and basic scripting.

### Day 2 — Tools Setup & Safety Review
- Verified local tooling: Windows 11 (AMD64), Python `3.13.18`, Node.js `v25.8.2`, Git `2.53.0.windows.1`.
- Confirmed Git author config (`Pavithran S <pavithrans.cs25@bitsathy.ac.in>`) and GitHub account `pavithranscs25`.
- Confirmed lab/repo safety rules: public repositories contain zero secrets, tokens, or sensitive personal data.

### Day 3 — Hardware, OS & File System Basics
- Captured real host environment specs via `baseline_check.py` (Windows 11 AMD64, 12 CPUs, Python `3.13.18`).
- Reviewed directory hierarchy, absolute vs relative paths, file permissions, and environment variables.

### Day 4 — Command-Line & File Navigation Practice (+ Core Logic Exercises)
- Practised directory inspection, script execution, and Git initialization (`init`, `add`, `commit`).
- Completed five conditional/loop baseline checks in `baseline_check.py`.

### Day 5 — Project Log Consolidation & GitHub Baseline
- Consolidated Days 1–4 notes into this structured project log.
- Target public repository: `https://github.com/pavithranscs25/open-hiring/tree/main/week1/domain-3-atlassian-codegeist`.

## Verified Script Output
Command: `python baseline_check.py` (exit code `0`)

```text
=== System & Environment Baseline ===
OS / Platform : Windows 11 (AMD64)
Python Version: 3.13.18
CPU Count     : 12
Current Dir   : C:\Users\Pavithran S\Desktop\weekly_task1\bit-week1-atlassian-codegeist
Dir Entries   : ['README.md', 'baseline_check.py', 'project_log.md']

=== Five Baseline Logic Checks ===
1. Vowel count ('Codegeist')     : 4
2. Palindrome ('Level')          : True
3. Sum of evens <= 20            : 110
4. 25 C to Fahrenheit            : 77.0
5. HTTP 200 / 404 classification : Success / Client Error

All baseline checks PASSED.
```

## Baseline Results Snapshot
| Metric / Check | Result |
| --- | --- |
| Safety check (no secrets/tokens committed) | Pass |
| System & environment script (`baseline_check.py`) | Exit code `0` — PASSED |
| Week 1 self-tests (5 logic checks) | All PASSED |
| Local Git commit initialized | Done |

## Challenges Faced & Lessons Learned
- Aligning the challenge's domain label between the selection sheet (Domain 3 column) and master PDF (Domain 2, p. 6) required covering both the project log and GitHub baseline deliverables cleanly.
- Keeping credentials out of source files and using GitHub CLI / Git Credential Manager cleanly enforces safe DevOps hygiene.
