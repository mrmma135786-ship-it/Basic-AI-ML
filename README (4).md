# 🐍 Basic ML/AI — Foundational Python Concepts

A single, well-organized Python project applying the core language concepts every
ML/AI workflow is built on, before moving into actual machine learning libraries.

## Objective

> Create a Python File and apply all the below concepts: variables and data types,
> conditional statements, loops, functions, list and dictionary comprehensions,
> exception handling, file handling, classes and objects, modules and packages.

## Repository Structure

```
├── main.py                # Primary script — walks through all 9 concepts in order
├── utils/                 # Custom local package (demonstrates "modules and packages")
│   ├── __init__.py
│   ├── math_utils.py      # factorial, is_prime, mean, Calculator class
│   └── string_utils.py    # reverse_words, count_vowels, to_title_case
└── data/                  # Created automatically when main.py runs (file I/O demo)
```

`data/` is generated at runtime and is git-ignored — run the script to produce it
yourself rather than pulling it from the repo.

## How to Run

No third-party dependencies — pure Python standard library.

```bash
git clone <your-repo-url>
cd basic-ml-ai-python-concepts
python main.py
```

The script prints a clearly labeled section for each concept as it runs.

## Concepts Covered

| # | Concept | Where it's demonstrated |
|---|---|---|
| 1 | Variables and data types | `demo_variables_and_data_types()` — int, float, str, bool, list, tuple, set, dict, `None`, type casting |
| 2 | Conditional statements | `demo_conditionals()` — if/elif/else, nested conditions, ternary expressions |
| 3 | Loops | `demo_loops()` — for, while, break/continue, `enumerate`, `zip`, nested loops |
| 4 | Functions | `demo_functions()` — default args, `*args`/`**kwargs`, recursion, lambdas, `map`/`filter` |
| 5 | List & dict comprehensions | `demo_comprehensions()` — list, nested, dict, and set comprehensions |
| 6 | Exception handling | `demo_exception_handling()` — try/except/else/finally, multiple except blocks, a custom exception class |
| 7 | File handling | `demo_file_handling()` — writing, appending, reading text files; JSON read/write; handling a missing file |
| 8 | Classes and objects | `demo_classes_and_objects()` — `Person`/`Student` inheritance, encapsulation, method overriding, `__str__` |
| 9 | Modules and packages | Top-of-file imports + `demo_modules_and_packages()` — built-in modules (`os`, `json`, `random`, `datetime`) alongside a custom local package (`utils`) |

## Why a Custom Package?

Rather than only importing built-in modules, `utils/` is a small hand-written
package with its own `__init__.py`, so the project demonstrates *both* sides of
"modules and packages": using Python's standard library **and** structuring and
importing your own code across multiple files.

## Tech Stack

Python 3 standard library only — no external dependencies.
