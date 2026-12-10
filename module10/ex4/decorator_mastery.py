#!/usr/bin/env python3

from collections.abc import Callable
from typing import Any
import functools
import time


def spell_timer(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")

        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        duration = end_time - start_time

        print(f"Spell completed in {duration:.3f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> Callable[[Any], Any]:
    def decorator(func: Callable[[Any], Any]) -> Callable[[Any], Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            power = kwargs.get('power', None)
            if power is not None and power >= min_power:
                return (func(*args, **kwargs))
            else:
                return ("Insufficient power for this spell")
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable[[Any], Any]:
    def decorator(func: Callable[[Any], Any]) -> Callable[[Any], Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    return (func(*args, **kwargs))
                except Exception:
                    if attempt < max_attempts:
                        print(f"Spell failed, retrying... "
                              f"(attempt {attempt}/{max_attempts})")
                    else:
                        return (f"Spell casting failed after "
                                f"{max_attempts} attempts")
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if ((len(name) >= 3) and
                all(c.isalpha() or c.isspace() for c in name)):
            return True
        else:
            return False

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return (f"Successfully cast {spell_name} with {power} power")


def main() -> None:

    test_powers = [5, 6, 24, 14]
    spell_names = ['flash', 'heal', 'tsunami', 'blizzard']
    mage_names = ['Riley', 'Nova', 'Jordan', 'Kai', 'Morgan', 'Sage']
    invalid_names = ['Jo', 'A', 'Alex123', 'Test@Name']

    print("Testing spell timer...")

    @spell_timer
    def say_hello() -> None:
        print("Hello!")
    say_hello()

    @spell_timer
    def fireball(target: str, power: int) -> None:
        time.sleep(0.1)
        print(f"Fireball hits {target} for {power} damage.")
    fireball("Goblin", 20)
    print()

    print("Testing power validator...")

    @power_validator(min_power=10)
    def cast_spell(spell_name: str, power: int) -> str:
        return (f"Successfully cast {spell_name} with {power} power")

    for spell_name in spell_names:
        for power in test_powers:
            result = cast_spell(spell_name, power=power)
            print(f"Spell: {spell_name}, Power: {power}, Result: {result}")
    print()

    print("Testing retry spell...")

    @retry_spell(max_attempts=3)
    def cast_retry_spell(spell_name: str, power: int) -> str:
        if power < 10:
            raise ValueError("Insufficient power")
        return (f"Successfully cast {spell_name} with {power} power")

    for spell_name in spell_names:
        for power in test_powers:
            result = cast_retry_spell(spell_name, power=power)
            print(f"Spell: {spell_name}, Power: {power}, Result: {result}")
    print()

    print("Testing MageGuild...")
    guild = MageGuild()
    for name in mage_names + invalid_names:
        is_valid = guild.validate_mage_name(name)
        print(f"Mage name: {name}, Valid: {is_valid}")

    for spell_name in spell_names:
        for power in test_powers:
            result = guild.cast_spell(spell_name, power=power)
            print(f"Mage spell: {spell_name}, "
                  f"Power: {power}, Result: {result}")


if __name__ == "__main__":
    main()
