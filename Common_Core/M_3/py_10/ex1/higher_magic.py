from collections.abc import Callable


def heal(target: str, power: int) -> str:
    return f"Heal, restores {target} for {power} HP"


def fireball(target: str, power: int) -> str:
    return f"Fireball, damages {target} for {power} HP"


def shield(target: str, power: int) -> str:
    return f"Shield, increases {target} protection for {power} HP"


def lightning(target: str, power: int) -> str:
    return f"Lightning, shocks {target} for {power} HP"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def comb(*args, **kwargs) -> tuple[str, str]:
        return (spell1(*args, **kwargs), spell2(*args, **kwargs))
    return comb


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def p_amp(target: str, power: int) -> str:
        power *= multiplier
        return base_spell(target, power)
    return p_amp


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def cond(*args, **kwargs):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        else:
            return "Spell fizzled"
    return cond


def spell_sequence(spells: list[Callable]) -> Callable:
    def seq(*args, **kwargs) -> list[str]:
        seq_text: list[str] = []
        for s in spells:
            seq_text.append(s(*args, **kwargs))
        return seq_text
    return seq


if __name__ == "__main__":

    SPELL_NAMES = [
        "heal", "fireball", "shield", "lightning"
    ]

    test_values = [19, 17, 18]
    test_targets = ['Dragon', 'Goblin', 'Wizard', 'Knight']

    print("\nTesting spell combiner...")
    combo_spell = spell_combiner(heal, shield)
    for i in combo_spell("Knight", 2):
        print(f" -{i}")

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print(mega_fireball("aaa", 10))

    print("\nTesting conditional caster...")
    cond_spell = conditional_caster(lightning, lightning)
    print(cond_spell("Dragon", 5))

    print("\nTesting spell sequence...")
    spell_seq = spell_sequence([heal, shield, lightning])
    for s in spell_seq("Wizard", 7):
        print(f" -{s}")
