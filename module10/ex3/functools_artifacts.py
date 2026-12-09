#!/usr/bin/env python3

from collections.abc import Callable
from typing import Any
import functools


def spell_reducer(spells: list[int], operation: str) -> int:
    """spell_reducer(spells, operation) - Reduce spell powers:
    • Use functools.reduce to combine all spell powers
    • Support operations: "add", "multiply", "max", "min"
    • Use operator module functions (add, mul, etc.)
    • Return the final reduced value
    • If spells is empty, return 0
    • If operation is unknown, properly handle the error"""
    if not spells:
        return 0

    if operation == "add":
        return (functools.reduce(lambda x, y: x + y, spells))
    elif operation == "multiply":
        return (functools.reduce(lambda x, y: x * y, spells))
    elif operation == "max":
        return (functools.reduce(lambda x, y: max(x, y), spells))
    elif operation == "min":
        return (functools.reduce(lambda x, y: min(x, y), spells))
    else:
        raise (ValueError("Unknown operation"))


def base_enchantment(power: int, element: str, target: str) -> str:
    return (f"Enchanted {target} with {element} at power {power}")


def partial_enchanter(
        base_enchantment: Callable[[int, str, str], str]
        ) -> dict[str, Callable[[Any], str]]:
    """partial_enchanter(base_enchantment) - Create partial applications:
    • Take a base enchantment function with signature
        (power: int, element: str, target: str) -> str
    • Use functools.partial to create 3 specialized versions
    • Each version pre-filling power=50 and the element"""
    enchantment_fire = functools.partial(
        base_enchantment, 50, "Fire")
    enchantment_ice = functools.partial(
        base_enchantment, 50, "Ice")
    enchantment_lightning = functools.partial(
        base_enchantment, 50, "Lightning")
    return ({
        "fire": enchantment_fire,
        "ice": enchantment_ice,
        "lightning": enchantment_lightning,
        })


def memoized_fibonacci(n: int) -> int:
    """memoized_fibonacci(n) - Cached fibonacci:
    • Use functools.lru_cache decorator for memoization
    • Implement fibonacci sequence calculation
    • Function should return the nth Fibonacci number
    • The cache should improve performance for repeated calls
    • Return the nth fibonacci number"""
    @functools.lru_cache(maxsize=128)
    def fibonacci(n: int) -> int:
        if n < 0:
            raise (ValueError("n must be non-negative."))
        elif n <= 1:
            return (n)
        else:
            return (fibonacci(n - 1) + fibonacci(n - 2))

    return fibonacci(n)


def spell_dispatcher() -> Callable[[Any], str]:
    """spell_dispatcher() - Create single dispatch system:
    • Use decorator functools.singledispatch to create a spell system
    • The base function receives Any and handles unknown spell type
    • Handle different types: int (damage spell),
        str (enchantment), list (multi-cast)
    • Return the dispatcher function
    • Each type should have appropriate spell behavior"""
    @functools.singledispatch
    def base_spell_system(arg: Any) -> str:
        return ("Unknown spell type.")

    @base_spell_system.register
    def _(arg: int) -> str:
        return (f"Damage spell with power {arg}.")

    @base_spell_system.register
    def _(arg: str) -> str:
        return (f"Enchantment spell: {arg}.")

    @base_spell_system.register(list)
    def _(arg: list[str]) -> str:
        return (f"Multi-cast spell: {arg}.")

    return (base_spell_system)


test_targets = ['Dragon', 'Goblin', 'Wizard', 'Knight']
test_elements = ['Fire', 'Ice', 'Lightning', 'Earth', 'Wind', 'Water']

spell_powers = [30, 22, 41, 15, 38, 27]
operations = ['add', 'multiply', 'max', 'min']
fibonacci_tests = [17, 16, 19]

test_types = [10, "fire", ["fire", "ice", "lightning"], 3.14]


def main() -> None:
    print("Testing spell reducer...")
    for operation in operations:
        result: Any = spell_reducer(spell_powers, operation)
        print(f"Operation: {operation}, Result: {result}")
    print()

    print("Testing partial enchanter...")
    for element in test_elements:
        try:
            enchanter = partial_enchanter(base_enchantment)[element.lower()]
            for target in test_targets:
                result = enchanter(target)
                print(f"Element: {element}, "
                      f"Target: {target}, "
                      f"Result: {result}")
        except KeyError:
            print(f"{element} is not supported: "
                  f"{base_enchantment(50, element, target)}")
    print()

    print("Testing memoized fibonacci...")
    for n in fibonacci_tests:
        result = memoized_fibonacci(n)
        print(f"Fibonacci({n}) = {result}")
    print()

    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()
    for enchant in test_types:
        result = dispatcher(enchant)
        print(f"Arg: {enchant}, Result: {result}")


if __name__ == "__main__":
    main()
