"""
Simple demonstration script.

This script greets the user and defines a couple of helper functions.  It's intended
as a starting point for learning how to write and run Python programs.
"""

from typing import Union


def greet(name: str) -> str:
    """Return a greeting string for the given name."""
    return f"Hello, {name}!"


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    Return the sum of two numbers.

    The parameters and return type use Python's typing module to illustrate basic
    type annotations. This function will work with integers and floats.
    """
    return a + b


if __name__ == "__main__":
    print("Welcome to the Hello Python project!")
    # Demonstrate the greet function
    print(greet("World"))
    # Demonstrate the add function
    result = add(2, 3)
    print("2 + 3 =", result)