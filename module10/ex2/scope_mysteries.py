#!/usr/bin/env python3

from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable[[], int]:
    """mage_counter() - Create a counting closure:
    • Return a function that counts how many times it’s been called
    • Each call should return the current count (starting from 1)
    • The counter should persist between calls
    • Creating two separate counters must yield independent state.
    • Use closure to maintain state without global variables"""
    count: int = 0

    def counter(step: int = 1) -> int:
        nonlocal count
        count += step
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    """spell_accumulator(initial_power) - Create power accumulator:
    • Return a function that accumulates power over time
    • Each call adds the given amount to the total power
    • Return the new total power after each addition
    • Start with initial_power as the base"""
    total_power: int = initial_power

    def accumulator(power: int) -> int:
        nonlocal total_power
        total_power += power
        return total_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    """enchantment_factory(enchantment_type) - Create enchantment functions:
    • Return a function that applies the specified enchantment
    • The returned function takes an item name and returns enchanted
        description
    • Format: "enchantment_type item_name" (e.g., "Flaming Sword")
    • Each factory creates functions with different enchantment types"""
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchant


def memory_vault() -> dict[str, Callable[..., Any]]:
    """memory_vault() - Create a memory management system:
    • Return a dict with ’store’ and ’recall’ functions
    • ’store’ function: takes (key, value) and stores the memory
    • ’recall’ function: takes (key) and returns stored value or
        "Memory not found"
    • Use closure to maintain private memory storage"""
    memory: dict[str, Any] = {}

    def store(key: str, value: Any) -> None:
        memory[key] = value

    def recall(key: str) -> Any:
        return memory.get(key, "Memory not found")

    return {'store': store, 'recall': recall}


initial_powers = [43, 57, 70]
power_additions = [8, 6, 6, 19, 8]
enchantment_types = ['Windy', 'Flaming', 'Dark']
items_to_enchant = ['Sword', 'Staff', 'Shield', 'Amulet']


def main() -> None:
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
    vault['store']("secret", "42")
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recalled 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()
