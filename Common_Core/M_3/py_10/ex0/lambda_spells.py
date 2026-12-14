
def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts,
                  key=(lambda item: item.get('power') or 0),
                  reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage:
                       (mage.get('power') or 0) >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: list[dict]) -> dict:

    max_power: int = 0
    min_power: int = 0
    avg_power: float = 0.0

    mages = list(filter(lambda mage: 'power' in mage, mages))

    if mages:
        max_power = max(mages, key=lambda mage: mage['power'])['power']
        min_power = min(mages, key=lambda mage: mage['power'])['power']
        avg_power = round(
            sum(map(lambda mage: mage['power'], mages)) / len(mages), 2)

    return {
            'max_power': max_power,
            'min_power': min_power,
            'avg_power': avg_power
            }


if __name__ == "__main__":

    artifacts = [
        {'name': 'Light Prism', 'power': 75, 'type': 'armor'},
        {'name': 'Lightning Rod', 'power': 71, 'type': 'weapon'},
        {'name': 'Fire Staff', 'power': 71, 'type': 'relic'},
        {'name': 'Water Chalice', 'power': 92, 'type': 'relic'}
        ]

    mages = [
        {'name': 'Sage', 'power': 72, 'element': 'ice'},
        {'name': 'Ash', 'power': 66, 'element': 'wind'},
        {'name': 'Rowan', 'power': 58, 'element': 'fire'},
        {'name': 'Storm', 'power': 88, 'element': 'shadow'},
        {'name': 'Morgan', 'power': 66, 'element': 'lightning'}
        ]

    spells = ['heal', 'shield', 'blizzard', 'fireball']

    print("\033cTesting artifact sorter...")
    for a in artifact_sorter(artifacts):
        print(a)

    print("\nTesting power filter...")
    for m in power_filter(mages, 70):
        print(m)

    print("\nTesting spell transformer...")
    print(" ".join(spell_transformer(spells)))

    print("\nTesting mage stats...")
    m_dict = mage_stats(mages)
    for m in m_dict:
        print(f"{m} = {m_dict[m]}")

    print()
