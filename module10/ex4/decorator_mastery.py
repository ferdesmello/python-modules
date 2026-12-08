#!/usr/bin/env python3

from collections.abc import Callable
from typing import Any



def spell_timer(func: Callable) -> Callable
    """spell_timer(func) - Time execution decorator:
    • Create a decorator that measures function execution time
    • Print "Casting function_name..." before execution
    • Print "Spell completed in X.XXX seconds" after execution (3 decimal places)
    • Use functools.wraps to preserve original function metadata
    • Return the original function’s result"""




def power_validator(min_power: int) -> Callable
    """power_validator(min_power) - Parameterized validation decorator:
    • Create a decorator factory that validates power levels
    • Applied on a standalone function
    • If power is valid (>= min_power), execute the function normally
    • If invalid, return "Insufficient power for this spell"
    • Use functools.wraps properly"""




def retry_spell(max_attempts: int) -> Callable
    """retry_spell(max_attempts) - Retry decorator:
    • Create a decorator that retries failed spells
    • If function raises an exception, retry up to max_attempts times
    • Print "Spell failed, retrying... (attempt n/max_attempts)"
    • If all attempts fail, return "Spell casting failed after max_attempts attempts"
    • If one attempt succeeds, return its result normally"""




class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool
    def cast_spell(self, spell_name: str, power: int) -> str
    """MageGuild class - Demonstrate staticmethod:
    • validate_mage_name(name) - Static method that checks if name is valid
    • Name is valid if it’s at least 3 characters and contains only letters/spaces
    • cast_spell(self, spell_name, power) - Instance method
    • Should use the power_validator decorator with min_power=10
    • When power is valid, return "Successfully cast spell_name with <power> power"
    • Otherwise return "Insufficient power for this spell"
    """




test_powers = [5, 6, 24, 14]
spell_names = ['flash', 'heal', 'tsunami', 'blizzard']
mage_names = ['Riley', 'Nova', 'Jordan', 'Kai', 'Morgan', 'Sage']
invalid_names = ['Jo', 'A', 'Alex123', 'Test@Name']


def main() -> None:
    print("Testing spell timer...")

    print()

    print("Testing power validator...")

    print()

    print("Testing retry spell...")

    print()

    print("Testing MageGuild...")


if __name__ == "__main__":
    main()
