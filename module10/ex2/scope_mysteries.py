#!/usr/bin/env python3

from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable[[], int]:
    count: int = 0

    def counter(step: int = 1) -> int:
        nonlocal count
        count += step
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    total_power: int = initial_power

    def accumulator(power: int) -> int:
        nonlocal total_power
        total_power += power
        return total_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchant


def memory_vault() -> dict[str, Callable[..., Any]]:
    memory: dict[str, Any] = {}

    def store(key: str, value: Any) -> None:
        memory[key] = value

    def recall(key: str) -> Any:
        return memory.get(key, "Memory not found")

    return {'store': store, 'recall': recall}


def main() -> None:

    initial_powers = [43, 57, 70]
    power_additions = [8, 6, 6, 19, 8]
    enchantment_types = ['Windy', 'Flaming', 'Dark']
    items_to_enchant = ['Sword', 'Staff', 'Shield', 'Amulet']

    print("Testing mage counter...")
    counter_a = mage_counter()
    print(f"Should print 1. counter_a(): {counter_a()}")
    print(f"Should print 2. counter_a(): {counter_a()}")
    print(f"Should print 3. counter_a(): {counter_a()}")
    counter_b = mage_counter()
    print(f"Should print 1. counter_b(): {counter_b()}")
    print(f"Should print 2. counter_b(): {counter_b()}")
    print(f"Should print 3. counter_b(): {counter_b()}")
    print()

    print("Testing spell accumulator...")
    accumulator = spell_accumulator(0)
    for initial_power in initial_powers:
        accumulator = spell_accumulator(initial_power)
        for addition in power_additions:
            print(f"Base {initial_power}, "
                  f"add {addition}, should be "
                  f"{accumulator(0) + addition}: "
                  f"{accumulator(addition)}")
    print()

    print("Testing enchantment factory...")
    for enchantment in enchantment_types:
        enchant_func = enchantment_factory(enchantment)
        for item in items_to_enchant:
            print(f"{enchant_func(item)}")
    print()

    print("Testing memory vault...")
    vault = memory_vault()
    print("Store 'secret' = 42")
    vault['store']("secret", 42)
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recalled 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()
