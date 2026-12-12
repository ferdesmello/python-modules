#!/usr/bin/env python3

from collections.abc import Callable


def fireball(target: str, power: int) -> str:
    return (f"Fireball hits {target} for {power} damage")


def lightning_bolt(target: str, power: int) -> str:
    return (f"Lightning bolt hits {target} for {power} damage")


def mind_control(target: str, power: int) -> str:
    return (f"Mind control affects {target} for {power} intensity")


def heal(target: str, power: int) -> str:
    return (f"Heal restores {target} for {power} HP")


def spell_combiner(
        spell1: Callable[[str, int], str],
        spell2: Callable[[str, int], str]
        ) -> Callable[[str, int], tuple[str, str]]:
    def combiner(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return combiner


def power_amplifier(
        base_spell: Callable[[str, int], str],
        multiplier: int
        ) -> Callable[[str, int], str]:
    def amplifier(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplifier


def conditional_caster(
        condition: Callable[[str, int], bool],
        spell: Callable[[str, int], str]
        ) -> Callable[[str, int], str]:
    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        else:
            return "Spell fizzled"
    return caster


def spell_sequence(
        spells: list[Callable[[str, int], str]]
        ) -> Callable[[str, int], list[str]]:
    def sequence(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]
    return sequence


def main() -> None:

    test_values = [13, 11, 19]
    test_targets = ['Dragon', 'Goblin', 'Wizard', 'Knight']

    spells: list[Callable[[str, int], str]] = [
        fireball,
        lightning_bolt,
        mind_control,
        heal
        ]

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    for target in test_targets:
        for power in test_values:
            print("Combined spell: "
                  f"{combined(target, power)[0]} and "
                  f"{combined(target, power)[1]}")
    print()

    print("Testing power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    for target in test_targets:
        for power in test_values:
            print(f"original: {power}, "
                  f"amplified: {mega_fireball(target, power)}")
    print()

    print("Testing conditional caster...")

    def condition_strong(target: str, power: int) -> bool:
        return (target != "Dragon" and power <= 15)

    caster = conditional_caster(condition_strong, fireball)
    for target in test_targets:
        for power in test_values:
            print(caster(target, power))
    print()

    print("Testing spell sequence...")
    sequence = spell_sequence(spells)
    for target in test_targets:
        for power in test_values:
            print(sequence(target, power))


if __name__ == "__main__":
    main()
