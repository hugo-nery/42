from collections.abc import Callable
from functools import wraps
from time import perf_counter, sleep
from typing import Any


# class MageGuild:
#     @staticmethod
#     def validate_mage_name(name: str) -> bool: pass
#     def cast_spell(self, spell_name: str, power: int) -> str: pass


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

    def validator(func: Callable) -> str:
        flag = False
        
        @wraps(func)
        def cast_spell(*args, **kwargs) -> Any:
            power = kwargs["power"] if "power" in kwargs else args[-1]
            
            for _ in range(max_attempts):
                res = func(*args, **kwargs)
            
            return "Insufficient power for this spell."

    return



if __name__ == "__main__":

    # @power_validator(20)
    def slow_ball(target: str | None, power: int) -> str:
        if power <= 2:
            for _ in range(power * 10):
                sleep(0.1)
        return "Slowball cast!"

    test_powers = [10, 25, 18, 13, 23]
    # mage_names = ['Ash', 'Rowan', 'Kai', 'Phoenix', 'Zara', 'Casey']
    # invalid_names = ['Jo', 'A', 'Alex123', 'Test@Name']

    print("Testing spell timer...")
    st_bt = spell_timer(slow_ball)
    print(f"Result: {st_bt(None, 2)}")

    print("\nTesting power validator...")
    pv_bt = power_validator(20)(slow_ball)
    for p in test_powers:
        print(f"{p} HP: {pv_bt(None, p)}")

    print("\nTesting retrying spell...")
    retry_spell()
    
