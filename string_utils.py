"""
string_utils.py
----------------
Custom module with string-related helper functions.
Part of the `utils` package (demonstrates: functions, comprehensions, exceptions).
"""


def reverse_words(sentence):
    """Reverse the order of words in a sentence (not the letters)."""
    return " ".join(sentence.split()[::-1])


def count_vowels(text):
    """Count vowels in a piece of text using a generator comprehension."""
    return sum(1 for ch in text.lower() if ch in "aeiou")


def to_title_case(text):
    """Convert text to Title Case, raising a clear error for non-string input."""
    if not isinstance(text, str):
        raise TypeError(f"Expected a string, got {type(text).__name__}")
    return text.title()
