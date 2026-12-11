#!/usr/bin/env python3

from typing import Any


def artifact_sorter(artifacts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(artifacts, key=lambda x: int(x["power"]), reverse=True)


def power_filter(
        mages: list[dict[str, Any]],
        min_power: int
        ) -> list[dict[str, Any]]:
    return list(filter(lambda x: x["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: list[dict[str, Any]]) -> dict[str, Any]:
    max_power: int = max(mages, key=lambda x: int(x["power"]))["power"]
    min_power: int = min(mages, key=lambda x: int(x["power"]))["power"]
    avg_power: float = sum(map(lambda x: int(x['power']), mages)) / len(mages)
    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": round(avg_power, 2),
    }


def main() -> None:

    artifacts = [
        {"name": "Earth Shield", "power": 62, "type": "weapon"},
        {"name": "Fire Staff", "power": 107, "type": "armor"},
        {"name": "Storm Crown", "power": 102, "type": "accessory"},
        {"name": "Crystal Orb", "power": 103, "type": "focus"},
    ]
    mages = [
        {"name": "Phoenix", "power": 81, "element": "ice"},
        {"name": "Luna", "power": 91, "element": "earth"},
        {"name": "Morgan", "power": 99, "element": "light"},
        {"name": "Alex", "power": 86, "element": "water"},
        {"name": "Riley", "power": 85, "element": "ice"},
    ]
    spells = ["blizzard", "darkness", "earthquake", "lightning"]

    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    print("Artfact name\t\tPower")
    for artifact in sorted_artifacts:
        print(f"{artifact['name']}\t\t{artifact['power']}")
    print()

    print("Testing power filter...")
    filtered_mages = power_filter(mages, 90)
    print("Cutoff mage power: 90")
    print("Mage name\tPower")
    for mage in filtered_mages:
        print(f"{mage['name']}\t\t{mage['power']}")
    print()

    print("Testing spell transformer...")
    transformed_spells = spell_transformer(spells)
    print("Transformed spells:")
    for spell in transformed_spells:
        print(spell)
    print()

    print("Testing mage stats...")
    stats = mage_stats(mages)
    print("Mage stats:")
    for key, value in stats.items():
        if isinstance(value, float):
            print(f"{key}: {value:.2f}")
        else:
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
