#!/usr/bin/env python3

from collections.abc import Callable
from typing import Any
import functools
from operator import add, mul


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    if operation == "add":
        return functools.reduce(lambda x, y: add(x, y), spells)
    elif operation == "mul":
        return functools.reduce(lambda x, y: mul(x, y), spells)
    elif operation == "max":
        return functools.reduce(lambda x, y: max(x, y), spells)
    elif operation == "min":
        return functools.reduce(lambda x, y: min(x, y), spells)
    else:
        raise ValueError("Unknown operation")


def base_enchantment(power: int, element: str, target: str) -> str:
    return f"Enchanted {target} with {element} at power {power}"


def partial_enchanter(
        base_enchantment: Callable[[int, str, str], str]
        ) -> dict[str, Callable[[str], str]]:
    enchantment_fire = functools.partial(
        base_enchantment, 50, "Fire")
    enchantment_ice = functools.partial(
        base_enchantment, 50, "Ice")
    enchantment_lightning = functools.partial(
        base_enchantment, 50, "Lightning")
    return {
        "fire": enchantment_fire,
        "ice": enchantment_ice,
        "lightning": enchantment_lightning,
        }


def memoized_fibonacci(n: int) -> int:
    @functools.lru_cache(maxsize=128)
    def fibonacci(n: int) -> int:
        if n < 0:
            raise ValueError("n must be non-negative.")
        elif n <= 1:
            return n
        else:
            return (fibonacci(n - 1) + fibonacci(n - 2))
    # memoized_fibonacci.cache_info = fibonacci.cache_info
    return fibonacci(n)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def base_spell_system(arg: Any) -> str:
        return "Unknown spell type."

    @base_spell_system.register
    def _(arg: int) -> str:
        return f"Damage spell with power {arg}."

    @base_spell_system.register
    def _(arg: str) -> str:
        return f"Enchantment spell: {arg}."

    @base_spell_system.register(list)
    def _(arg: list[str]) -> str:
        return f"Multi-cast spell: {arg}."

    return base_spell_system


def main() -> None:

    test_targets = ['Dragon', 'Goblin', 'Wizard', 'Knight']
    test_elements = ['Fire', 'Ice', 'Lightning', 'Earth', 'Wind', 'Water']

    spell_powers = [30, 22, 41, 15, 38, 27]
    operations = ['add', 'mul', 'max', 'min']
    fibonacci_tests = [17, 16, 19]

    test_types = [10, "fire", ["fire", "ice", "lightning"], 3.14]

    print("Testing spell reducer...")
    for operation in operations:
        result: Any = spell_reducer(spell_powers, operation)
        print(f"Operation: {operation}, Result: {result}")
    print()

    print("Testing partial enchanter...")
    enchanter = partial_enchanter(base_enchantment)
    for element in test_elements:
        for target in test_targets:
            try:
                enchant = enchanter[element.lower()]
                result = enchant(target)
                print(f"Element: {element}, "
                      f"Target: {target}, "
                      f"Result: {result}")
            except KeyError:
                print(f"{element} is not supported")
    print()

    print("Testing memoized fibonacci...")
    for n in fibonacci_tests:
        result = memoized_fibonacci(n)
        print(f"Fibonacci({n}) = {result}")
        # print(memoized_fibonacci.cache_info())
    print()

    print("Testing spell dispatcher...")
    dispatcher = spell_dispatcher()
    for spell_arg in test_types:
        result = dispatcher(spell_arg)
        print(f"Arg: {spell_arg}, Result: {result}")


if __name__ == "__main__":
    main()
