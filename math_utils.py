"""
math_utils.py
--------------
Custom module with reusable math helper functions and a small class.
Part of the `utils` package (demonstrates: functions, recursion, classes/objects).
"""


def factorial(n):
    """Recursively compute n! (n factorial)."""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


def is_prime(n):
    """Return True if n is a prime number, else False."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def mean(values):
    """Return the arithmetic mean of a list of numbers."""
    if not values:
        raise ValueError("Cannot compute mean of an empty list")
    return sum(values) / len(values)


class Calculator:
    """A tiny calculator class demonstrating classes, objects, and encapsulation."""

    def __init__(self, name="Calculator"):
        self.name = name
        self._history = []  # "private" attribute by convention (leading underscore)

    def add(self, a, b):
        result = a + b
        self._history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        self._history.append(f"{a} - {b} = {result}")
        return result

    def get_history(self):
        """Return a copy of the history so callers can't mutate internal state."""
        return list(self._history)

    def __str__(self):
        return f"{self.name} (operations performed: {len(self._history)})"
