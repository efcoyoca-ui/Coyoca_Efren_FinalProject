"""
utils.py

Contains helper functions for password generation
and password strength checking.
"""

import random
import string


def generate_password(length=12):
    """
    Generates a random secure password.

    Args:
        length (int): Password length

    Returns:
        str: Generated password
    """

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = "".join(
        random.choice(characters)
        for _ in range(length)
    )

    return password


def check_password_strength(password):
    """
    Evaluates password strength.

    Args:
        password (str): Password string

    Returns:
        str: Weak, Medium, or Strong
    """

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in string.punctuation for char in password)

    score = sum([
        has_upper,
        has_lower,
        has_digit,
        has_special
    ])

    if len(password) >= 12 and score == 4:
        return "Strong"

    if len(password) >= 8 and score >= 3:
        return "Medium"

    return "Weak"