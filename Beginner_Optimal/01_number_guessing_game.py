"""
01_number-guessing-game.py
Number Guessing Game (Structured Version)

A simple console number guessing game with clean separation of concerns.
- Configuration is stored in a dataclass (GameConfig).
- Game logic is separated from input validation (testable + maintainable).
- Uses an enum (GuessResult) to represent guess outcomes clearly.

Author: Drew Mayberry
Date: 2026-01-19
"""

import random
from dataclasses import dataclass
from enum import Enum, auto


class GuessResult(Enum):
    """Represents how a user's guess compares to the target number."""

    TOO_LOW = auto()
    TOO_HIGH = auto()
    CORRECT = auto()


@dataclass(frozen=True)
class GameConfig:
    """Configuration for the game (inclusive range for valid guesses)."""

    low: int = 1
    high: int = 10


def evaluate_guess(guess: int, target: int) -> GuessResult:
    """
    Compare a guess to the target and return the outcome.

    Args:
        guess: The user's guessed number.
        target: The randomly generated target number.

    Returns:
        A GuessResult indicating whether the guess is too low, too high, or correct.
    """
    if guess < target:
        return GuessResult.TOO_LOW
    if guess > target:
        return GuessResult.TOO_HIGH
    return GuessResult.CORRECT


def get_valid_guess(low: int, high: int) -> int:
    """
    Prompt until the user enters a valid integer within the inclusive range [low..high].

    This function owns input parsing + validation so main() stays clean.

    Args:
        low: Inclusive lower bound for valid guesses.
        high: Inclusive upper bound for valid guesses.

    Returns:
        A validated integer guess within the range [low..high].
    """
    while True:
        raw = input(f"Enter a guess ({low}-{high}): ").strip()

        try:
            guess = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if not (low <= guess <= high):
            print(f"Out of range. Enter a number from {low} to {high}.")
            continue

        return guess


def main() -> None:
    """
    Program entry point.

    Creates a game configuration, generates a target number, then loops until the user
    guesses correctly while tracking attempt count.
    """
    config = GameConfig()
    target = random.randint(config.low, config.high)
    attempts = 0

    while True:
        guess = get_valid_guess(config.low, config.high)
        attempts += 1

        result = evaluate_guess(guess, target)

        if result == GuessResult.TOO_LOW:
            print(f"{guess} is too low. Try again.")
        elif result == GuessResult.TOO_HIGH:
            print(f"{guess} is too high. Try again.")
        else:
            print(f"{guess} is the correct number! 🎉")
            print(f"You got it in {attempts} attempt(s).")
            return


if __name__ == "__main__":
    # Main entry point when executed directly (not imported as a module).
    main()
