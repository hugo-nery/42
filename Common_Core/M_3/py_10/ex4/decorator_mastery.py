from collections.abc import Callable
from functools import wraps
from time import perf_counter, sleep
from typing import Any
from random import choice


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def timer(*args, **kwargs) -> Any:
        print(f"Casting {func.__name__}...")
        start = perf_counter()
        res = func(*args, **kwargs)
        print(f"Spell completed in {(perf_counter() - start):.3f} seconds")
        return res
    return timer


def power_validator(min_power: int) -> Callable:
    def validator(func: Callable) -> Callable:
        @wraps(func)
        def cast_spell(*args, **kwargs) -> Any:
            power = kwargs["power"] if "power" in kwargs else args[-1]
            if power >= min_power:
                return func(*args, **kwargs)
            return "Insufficient power for this spell."
        return cast_spell
    return validator


def retry_spell(max_attempts: int) -> Callable:
    def validator(func: Callable) -> Callable:
        @wraps(func)
        def cast_spell(*args, **kwargs) -> Any:
            for t in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print("Spell failed, retrying... "
                          f"(attempt {t}/{max_attempts})")
            return f"Spell casting failed after {max_attempts} attempts."
        return cast_spell
    return validator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return (len(name) >= 3
                and not name.isspace()
                and all(c.isalpha() or c.isspace() for c in name))

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power."


if __name__ == "__main__":

    # @power_validator(20)
    def slow_ball(target: str | None, power: int) -> str:
        if power <= 2:
            for _ in range(power * 10):
                sleep(0.1)
        if power > 100:
            raise ValueError("Tooooo much power..... Boooommm")

        return "Slowball cast!"

    test_powers = [10, 25, 20, 13, 23]
    mage_names = ['Ash', 'Rowan', 'Kai', 'Phoenix', 'Zara', 'Casey']
    invalid_names = ['Jo', 'A', 'Alex123', 'Test@Name']

    print("\nTesting spell timer...")
    st_bt = spell_timer(slow_ball)
    print(f"Result: {st_bt(None, 2)}")

    print("\nTesting power validator...")
    pv_bt = power_validator(20)(slow_ball)
    for p in test_powers:
        print(f"{p} HP: {pv_bt(None, p)}")

    print("\nTesting retrying spell...")
    rs_bt = retry_spell(3)(slow_ball)
    print(rs_bt(None, 101))
    print(rs_bt(None, 100))

    print("\nTesting MageGuild...")
    mg = MageGuild()
    print(mg.validate_mage_name(choice(mage_names)))
    print(mg.validate_mage_name(choice(invalid_names)))

    print(mg.cast_spell("Lightning", 15))
    print(mg.cast_spell("Heal", 5), end="\n\n")
