# TDD Lab – Cipher

## Requirements

- Python 3.13+
- pytest
- pytest-cov

Install dependencies:

```
pip install pytest pytest-cov
```

---

## File Overview

| File | Description |
|---|---|
| `cipher.py` | All cipher logic — `cipher` class (Task 1) and `Cipher` class (Task 2) |
| `testcipher.py` | Unit tests for Task 1 (`cipher` class) |
| `test_Cipher.py` | Unit tests for Task 2 (`Cipher.encode()`) using Equivalence Partitioning |
| `coverage_html/` | Generated HTML coverage report — open `index.html` in a browser |

---

## Run Task 1 tests only

```
python -m pytest testcipher.py -v
```

## Run Task 2 tests only

```
python -m pytest test_Cipher.py -v
```

## Run all tests

```
python -m pytest testcipher.py test_Cipher.py -v
```

---

## Generate coverage report (HTML)

This runs all tests, measures branch coverage, and writes the HTML report:

```
python -m pytest testcipher.py test_Cipher.py --cov=cipher --cov-branch --cov-report=html:coverage_html --cov-report=term-missing -v
```

Then open `coverage_html/index.html` in your browser to view the report.

---

## What the flags mean

| Flag | Meaning |
|---|---|
| `--cov=cipher` | Measure coverage for `cipher.py` |
| `--cov-branch` | Enable branch coverage (not just line coverage) |
| `--cov-report=html:coverage_html` | Write HTML report to the `coverage_html/` folder |
| `--cov-report=term-missing` | Also print a summary in the terminal showing missed lines |
| `-v` | Verbose — shows each test name and pass/fail |

---

## Expected results

```
25 passed, 0 failed
Coverage: 100% (statements and branches)
```
