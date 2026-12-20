"""Small, deterministic exercises with no interpreter for user input."""

import re
from collections.abc import Callable
from dataclasses import dataclass

VARIANTS = 25


@dataclass(frozen=True)
class Question:
    prompt: str
    example: str
    answer: int
    explanation: str

    def __post_init__(self):
        if type(self.answer) is not int or not all(
            s.strip() for s in (self.prompt, self.example, self.explanation)
        ):
            raise ValueError(
                "Supply a prompt, example, integer answer and explanation."
            )

    def check(self, submitted: str) -> bool:
        if not isinstance(submitted, str) or not re.fullmatch(
            r"[+-]?[0-9]{1,12}", submitted.strip()
        ):
            raise ValueError("Enter one whole number of up to 12 digits.")
        return int(submitted) == self.answer


@dataclass(frozen=True)
class Skill:
    key: str
    name: str
    hint: str
    generate: Callable[[int], Question]

    def item(self, number: int) -> Question:
        if type(number) is not int or not 1 <= number <= VARIANTS:
            raise ValueError(f"Choose an example between 1 and {VARIANTS}.")
        return self.generate(number)


def skill(key, name, hint):
    """Bind presentation metadata without registering global mutable state."""

    def decorate(fn):
        return Skill(key, name, hint, fn)

    return decorate
