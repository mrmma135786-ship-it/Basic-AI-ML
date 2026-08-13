"""
main.py
=======================================================================
Basic ML/AI — Foundational Python Concepts
=======================================================================
Before working with Machine Learning / AI libraries, this script drills
the core Python building blocks every ML/AI workflow relies on:

    1. Variables and data types
    2. Conditional statements
    3. Loops
    4. Functions
    5. List and dictionary comprehensions
    6. Exception handling
    7. File handling
    8. Classes and objects
    9. Modules and packages

Run with:
    python main.py
=======================================================================
"""

# -----------------------------------------------------------------------
# 9. MODULES AND PACKAGES — imports live at the top, per Python convention.
#    Below we import both built-in modules and our own custom package
#    (see the `utils/` folder) to show both sides of this concept.
# -----------------------------------------------------------------------
import os                          # built-in module: filesystem operations
import json                        # built-in module: JSON file handling
import random                      # built-in module: random number generation
from datetime import datetime      # built-in module: date/time

from utils import math_utils, string_utils    # our own custom package
from utils.math_utils import Calculator        # importing a class directly


def print_header(title):
    """Small helper used throughout to make console output easy to scan."""
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# =========================================================================
# 1. VARIABLES AND DATA TYPES
# =========================================================================
def demo_variables_and_data_types():
    print_header("1. Variables and Data Types")

    # Numeric types
    age = 21                     # int
    gpa = 3.85                   # float
    is_enrolled = True           # bool

    # Text type
    name = "Ayesha"               # str

    # Collection types
    subjects = ["Math", "Physics", "CS"]           # list      — ordered, mutable
    coordinates = (33.6844, 73.0479)               # tuple     — ordered, immutable
    unique_grades = {"A", "B", "A", "C"}           # set       — unordered, unique values
    profile = {"name": name, "age": age, "gpa": gpa}  # dict   — key/value pairs

    empty_value = None            # NoneType

    for label, value in [
        ("name", name), ("age", age), ("gpa", gpa), ("is_enrolled", is_enrolled),
        ("subjects", subjects), ("coordinates", coordinates),
        ("unique_grades", unique_grades), ("profile", profile),
        ("empty_value", empty_value),
    ]:
        print(f"{label:<14} = {value!r:<40} ({type(value).__name__})")

    # Type conversion / casting
    age_as_text = str(age)
    gpa_rounded = int(gpa)      # float -> int (truncates, does not round)
    print(f"\nType casting: str(age) -> {age_as_text!r} | int(gpa) -> {gpa_rounded}")

    return profile   # reused later by other demo functions


# =========================================================================
# 2. CONDITIONAL STATEMENTS
# =========================================================================
def classify_grade(score):
    """Return a letter grade for a numeric score using if / elif / else."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def demo_conditionals():
    print_header("2. Conditional Statements")

    scores = [95, 82, 71, 55, 68]
    for score in scores:
        grade = classify_grade(score)
        status = "Pass" if score >= 60 else "Fail"   # ternary / conditional expression
        print(f"Score {score:3d} -> Grade {grade}, Status: {status}")

    # Nested conditionals
    weather, has_umbrella = "rainy", False
    if weather == "rainy":
        if has_umbrella:
            print("\nIt's rainy, but you have an umbrella. Go ahead!")
        else:
            print("\nIt's rainy and you have no umbrella. Maybe wait it out.")
    else:
        print("\nWeather looks fine, enjoy your day!")


# =========================================================================
# 3. LOOPS
# =========================================================================
def demo_loops():
    print_header("3. Loops")

    # for loop over a range
    print("Even numbers 0-10:", [i for i in range(11) if i % 2 == 0])

    # while loop
    print("\nCountdown: ", end="")
    countdown = 5
    while countdown > 0:
        print(countdown, end=" ")
        countdown -= 1
    print("Liftoff!")

    # loop with break (search) and continue (skip)
    print("\nFirst prime number greater than 20:", end=" ")
    n = 21
    while True:
        if not math_utils.is_prime(n):
            n += 1
            continue
        print(n)
        break

    # enumerate + zip together
    subjects, scores = ["Math", "Physics", "CS"], [88, 91, 95]
    print("\nSubject scores (enumerate + zip):")
    for index, (subject, score) in enumerate(zip(subjects, scores), start=1):
        print(f"  {index}. {subject}: {score}")

    # nested loop — small multiplication table
    print("\nMultiplication table (3x3):")
    for row in range(1, 4):
        for col in range(1, 4):
            print(f"{row * col:4d}", end="")
        print()


# =========================================================================
# 4. FUNCTIONS
# =========================================================================
def greet(name, greeting="Hello"):
    """Function with a default argument."""
    return f"{greeting}, {name}!"


def summarize_scores(*scores, **labels):
    """Function using *args (variable positional) and **kwargs (variable keyword)."""
    total = sum(scores)
    avg = total / len(scores) if scores else 0
    extra_info = ", ".join(f"{k}={v}" for k, v in labels.items())
    summary = f"Total={total}, Average={avg:.2f}"
    return f"{summary}, {extra_info}" if extra_info else summary


def demo_functions():
    print_header("4. Functions")

    print(greet("Bilal"))
    print(greet("Sara", greeting="Welcome"))
    print(summarize_scores(88, 91, 95, course="CS101", term="Fall"))

    # Recursion (delegated to our custom module)
    print(f"\n5! (factorial, recursive, from utils.math_utils) = {math_utils.factorial(5)}")

    # Lambda function
    square = lambda x: x ** 2
    print(f"square(7) via lambda = {square(7)}")

    # Higher-order functions: map, filter
    numbers = [1, 2, 3, 4, 5, 6]
    squared = list(map(square, numbers))
    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"map(square, {numbers})  = {squared}")
    print(f"filter(even, {numbers}) = {evens}")


# =========================================================================
# 5. LIST AND DICTIONARY COMPREHENSIONS
# =========================================================================
def demo_comprehensions():
    print_header("5. List and Dictionary Comprehensions")

    numbers = range(1, 11)

    squares = [n ** 2 for n in numbers]                       # list comprehension
    even_squares = [n ** 2 for n in numbers if n % 2 == 0]    # with a filter condition
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flattened = [value for row in matrix for value in row]   # nested comprehension

    print(f"Squares 1-10:        {squares}")
    print(f"Even squares 1-10:   {even_squares}")
    print(f"Flattened matrix:    {flattened}")

    square_map = {n: n ** 2 for n in numbers}                 # dict comprehension
    print(f"\nNumber -> square map: {square_map}")

    subjects, scores = ["Math", "Physics", "CS", "Art"], [88, 91, 95, 40]
    passing_only = {s: sc for s, sc in zip(subjects, scores) if sc >= 60}
    print(f"Passing subjects only: {passing_only}")

    unique_lengths = {len(word) for word in subjects}         # set comprehension (bonus)
    print(f"Unique subject-name lengths: {unique_lengths}")


# =========================================================================
# 6. EXCEPTION HANDLING
# =========================================================================
class InvalidScoreError(Exception):
    """Custom exception raised when a score falls outside the valid 0-100 range."""
    pass


def validate_score(score):
    if not isinstance(score, (int, float)):
        raise TypeError(f"Score must be numeric, got {type(score).__name__}")
    if not (0 <= score <= 100):
        raise InvalidScoreError(f"Score {score} is out of the valid 0-100 range")
    return score


def demo_exception_handling():
    print_header("6. Exception Handling")

    # try / except / else / finally
    for n in [10, 0, 5]:
        try:
            result = 100 / n
        except ZeroDivisionError:
            print(f"100 / {n} -> Error: cannot divide by zero")
        else:
            print(f"100 / {n} = {result}")
        finally:
            print("  (division attempt checked)")

    # Multiple except blocks + a custom exception
    print()
    for score in [95, -10, "abc", 150]:
        try:
            validate_score(score)
        except TypeError as e:
            print(f"Score {score!r} rejected -> TypeError: {e}")
        except InvalidScoreError as e:
            print(f"Score {score!r} rejected -> InvalidScoreError: {e}")
        else:
            print(f"Score {score!r} is valid.")


# =========================================================================
# 7. FILE HANDLING
# =========================================================================
def demo_file_handling(profile):
    print_header("7. File Handling")

    os.makedirs("data", exist_ok=True)
    text_path = os.path.join("data", "profile.txt")
    json_path = os.path.join("data", "profile.json")

    # Writing to a text file
    with open(text_path, "w") as f:
        f.write(f"Name: {profile['name']}\n")
        f.write(f"Age: {profile['age']}\n")
        f.write(f"GPA: {profile['gpa']}\n")
    print(f"Wrote profile to {text_path}")

    # Appending to a text file
    with open(text_path, "a") as f:
        f.write(f"Logged at: {datetime.now().isoformat(timespec='seconds')}\n")
    print(f"Appended timestamp to {text_path}")

    # Reading a text file back
    with open(text_path, "r") as f:
        contents = f.read()
    print(f"\nContents of {text_path}:\n{contents}")

    # Writing/reading structured data with JSON (common in ML/AI data pipelines)
    with open(json_path, "w") as f:
        json.dump(profile, f, indent=2)
    with open(json_path, "r") as f:
        loaded_profile = json.load(f)
    print(f"Round-tripped profile through JSON ({json_path}): {loaded_profile}")

    # Handling a missing file gracefully
    try:
        with open(os.path.join("data", "does_not_exist.txt")) as f:
            f.read()
    except FileNotFoundError as e:
        print(f"\nExpected error handled gracefully: {e}")


# =========================================================================
# 8. CLASSES AND OBJECTS
# =========================================================================
class Person:
    """Base class demonstrating encapsulation and basic OOP structure."""

    def __init__(self, name, age):
        self.name = name
        self._age = age              # "protected" attribute by convention

    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self._age} years old."

    def __str__(self):
        return f"Person({self.name}, {self._age})"


class Student(Person):
    """Derived class demonstrating inheritance and method overriding."""

    def __init__(self, name, age, subjects):
        super().__init__(name, age)      # reuse the parent constructor
        self.subjects = subjects
        self.grades = {}

    def record_grade(self, subject, score):
        self.grades[subject] = validate_score(score)

    def average_grade(self):
        return math_utils.mean(list(self.grades.values()))

    def introduce(self):                 # method overriding
        return f"{super().introduce()} I'm studying {', '.join(self.subjects)}."

    def __str__(self):
        return f"Student({self.name}, subjects={self.subjects})"


def demo_classes_and_objects():
    print_header("8. Classes and Objects")

    student = Student("Zara", 20, ["Math", "AI", "Statistics"])
    print(student.introduce())

    for subject, score in zip(student.subjects, [92, 87, 95]):
        student.record_grade(subject, score)

    print(f"Grades: {student.grades}")
    print(f"Average grade: {student.average_grade():.2f}")
    print(student)

    # Using our custom Calculator class from utils.math_utils
    calc = Calculator("StudentCalc")
    calc.add(10, 5)
    calc.subtract(20, 8)
    print(f"\n{calc}")
    print(f"History: {calc.get_history()}")


# =========================================================================
# 9. MODULES AND PACKAGES (continued) — using our custom package + built-ins
# =========================================================================
def demo_modules_and_packages():
    print_header("9. Modules and Packages")

    sentence = "machine learning starts with strong python foundations"
    print(f"Original:                          {sentence}")
    print(f"Reversed words (utils.string_utils): {string_utils.reverse_words(sentence)}")
    print(f"Vowel count (utils.string_utils):    {string_utils.count_vowels(sentence)}")
    print(f"Title case (utils.string_utils):     {string_utils.to_title_case(sentence)}")
    print(f"\nis_prime(17) (utils.math_utils) = {math_utils.is_prime(17)}")

    # Built-in modules
    print(f"random.randint(1, 100) (random)  = {random.randint(1, 100)}")
    print(f"Timestamp (datetime)              = {datetime.now().isoformat(timespec='seconds')}")
    print(f"Working directory (os)            = {os.getcwd()}")


# =========================================================================
# MAIN ENTRY POINT
# =========================================================================
def main():
    profile = demo_variables_and_data_types()
    demo_conditionals()
    demo_loops()
    demo_functions()
    demo_comprehensions()
    demo_exception_handling()
    demo_file_handling(profile)
    demo_classes_and_objects()
    demo_modules_and_packages()

    print_header("All concepts demonstrated successfully")


if __name__ == "__main__":
    main()
