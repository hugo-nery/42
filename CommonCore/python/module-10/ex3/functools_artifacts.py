from functools import reduce, partial, lru_cache, singledispatch
from operator import add, mul
from collections.abc import Callable
from typing import Any

def base_enchantment(power: int, element: str, target: str) -> str:
    return f"{element.capitalize()}, with {power}HP, attacks {target}."


def spell_reducer(spells: list[int], operation: str) -> int:
    op_dict: dict[str, Callable] = {
        "add": add,
        "multiply": mul,
        "max": max,
        "min": min
    }
    if operation not in op_dict:
        raise ValueError("Invalid operation")
    if not spells:
        return 0
    return reduce(op_dict[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        "air": partial(base_enchantment, power=50, element="air"),
        "ice": partial(base_enchantment, power=50, element="ice"),
        "fire": partial(base_enchantment, power=50, element="fire")
    }


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n <= 2:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def base_spell(entry: Any) -> str:
        return "Unknown spell type"
    
    @base_spell.register
    def int_spell(entry: int) -> str:
        return f"Damage spell: {entry} damage"
    
    @base_spell.register
    def str_spell(entry: str) -> str:
        return f"Enchantment: {entry}"

    @base_spell.register
    def list_spell(entry: list) -> str:
        if not entry:
            return f"Multi-cast: but no spells passed"
        return f"Multi-cast: {len(entry)} spell(s)"

    return base_spell


if __name__ == "__main__":

    spell_powers = [39, 30, 48, 19, 25, 34]
    operations = ['add', 'multiply', 'max', 'min']

    print("\nTesting spell reducer...")
    try:
        print(f"Sum: {spell_reducer(spell_powers, operations[0])}")
        print(f"Product: {spell_reducer(spell_powers, operations[1])}")
        print(f"Max: {spell_reducer(spell_powers, operations[2])}")
        print(f"Min: {spell_reducer(spell_powers, 'coco')}")
    except ValueError as ve:
        print(ve)

    print("\nTesting partial enchanter...")
    p_e = partial_enchanter(base_enchantment)
    print(p_e['fire'](target="shield"))
    
    print("\nTesting memoized fibonacci...")
    print(f"Fib (0): {memoized_fibonacci(0)}")
    print(f"Fib (1): {memoized_fibonacci(1)}")
    print(f"Fib (10): {memoized_fibonacci(10)}")
    print(f"Fib (15): {memoized_fibonacci(15)}")

    print("\nTesting spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(42))
    print(dispatcher("fireball"))
    print(dispatcher(["heal", "shield", "lightning"]))
    print(dispatcher(4.2))

    print()
