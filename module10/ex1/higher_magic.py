#!/usr/bin/env python3

from collections.abc import Callable


def fireball(target: str, power: int) -> str:
    return (f"Fireball hits {target} for {power} damage.")


def lightning_bolt(target: str, power: int) -> str:
    return (f"Lightning bolt hits {target} for {power} damage.")


def mind_control(target: str, power: int) -> str:
    return (f"Mind control affects {target} for {power} intensity.")


def heal(target: str, power: int) -> str:
    return (f"Heal restores {target} for {power} HP")


def condition_strong(target: str, power: int) -> bool:
    return (target != "Dragon" and power >= 15)


def spell_combiner(
        spell1: Callable[[str, int], str],
        spell2: Callable[[str, int], str]
        ) -> Callable[[str, int], tuple[str, str]]:
    """spell_combiner(spell1, spell2) - Combine two spells:
    • Return a new function that calls both spells with the same arguments
    • The combined spell should return a tuple of both results
    • Example: combined = spell_combiner(fireball, heal)"""
    def combiner(target: str, power: int) -> tuple[str, str]:
        return (spell1(target, power), spell2(target, power))
    return combiner


def power_amplifier(
        base_spell: Callable[[str, int], str],
        multiplier: int
        ) -> Callable[[str, int], str]:
    """power_amplifier(base_spell, multiplier) - Amplify spell power:
    • Returns a function with the same signature as the original spell
    • Returns a new spell where the power is multiplied before casting.
    • Example: mega_fireball = power_amplifier(fireball, 3)"""
    def amplifier(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplifier


def conditional_caster(
        condition: Callable[[str, int], bool],
        spell: Callable[[str, int], str]
        ) -> Callable[[str, int], str]:
    """conditional_caster(condition, spell) - Cast spell conditionally:
    • Returns a new spell that only casts if a condition is True.
    • If condition fails, return "Spell fizzled"
    • Both condition and spell receive the same arguments"""
    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        else:
            return ("Spell fizzled")
    return caster


def spell_sequence(
        spells: list[Callable[[str, int], str]]
        ) -> Callable[[str, int], list[str]]:
    """spell_sequence(spells) - Create spell sequence:
    • Return a function that casts all spells in order
    • Each spell receives the same arguments
    • Returns a list of all spell results"""
    def sequence(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]
    return sequence


test_values = [13, 11, 19]
test_targets = ['Dragon', 'Goblin', 'Wizard', 'Knight']


def main() -> None:
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    for target in test_targets:
        for power in test_values:
            print(f"{combined(target, power)[0]} "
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
    for target in test_targets:
        for power in test_values:
            caster = conditional_caster(condition_strong, fireball)
            print(caster(target, power))
    print()

    print("Testing spell sequence...")
    sequence = spell_sequence([fireball, lightning_bolt, mind_control, heal])
    for target in test_targets:
        for power in test_values:
            print(sequence(target, power))


if __name__ == "__main__":
    main()
