"""
01_number-guessing-game.py
Number Guessing Game

A simple console number guessing game.
- Generates a random target number in the inclusive range [LOW..HIGH].
- Prompts the user until they guess correctly.
- Validates input to prevent crashes and enforce range rules.

Author: Drew Mayberry
Date: 2026-01-19
"""

import random


def number_guessing() -> None:
    """Run the number guessing game loop until the user guesses the target."""
    LOW = 1
    HIGH = 10

    # Generate a random target number in the inclusive range [LOW..HIGH].
    target = random.randint(LOW, HIGH)
    attempts = 0

    while True:
        # Read and sanitize input (removes accidental leading/trailing spaces).
        raw = input(f"Enter guess between ({LOW}-{HIGH}): ").strip()

        # Reject non-numeric input (prevents ValueError when converting to int).
        if not raw.isdigit():
            print("Invalid input. Please enter a whole number.")
            continue

        guess = int(raw)

        # Enforce range constraints so the game behavior stays predictable.
        if not (LOW <= guess <= HIGH):
            print(f"Out of range. Enter a number between {LOW} and {HIGH}.")
            continue

        attempts += 1

        # Provide feedback to guide the next guess.
        if guess < target:
            print(f"{guess} is too low.")
        elif guess > target:
            print(f"{guess} is too high.")
        else:
            # Success path: print results and exit the loop.
            print(f"{guess} is the correct number!")
            print(f"You got it in {attempts} attempt(s).")
            break


if __name__ == "__main__":
    # Main entry point for running this file as a script.
    number_guessing()
