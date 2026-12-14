from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable:
    c: int = 0

    def counter() -> int:
        nonlocal c
        c += 1
        return c
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    accumulated_power: int = initial_power

    def accumulator(increase: int) -> int:
        nonlocal accumulated_power
        accumulated_power += increase
        return accumulated_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    # return lambda item_name : (f"{enchantment_type} {item_name}")
    def enchanted(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"
    return enchanted


def memory_vault() -> dict[str, Callable]:
    memory_dict: dict[str, Any] = {}

    def store(key: str, value: Any) -> str:
        memory_dict[key] = value
        return f"Store '{key}' = {value}"

    def recall(key: str) -> str:
        res: Any = "Memory not found"
        if key in memory_dict:
            res = memory_dict[key]
        return f"Recall '{key}': {res}"

    return {"store": store, "recall": recall}


if __name__ == "__main__":

    print("\nTesting mage counter...")
    counter_a = mage_counter()
    for i in range(1, 3):
        print(f"counter_a call {i}: {counter_a()}")

    print()
    counter_b = mage_counter()
    for i in range(1, 2):
        print(f"counter_b call {i}: {counter_b()}")

    print("\nTesting spell accumulator...")
    base: int = 100
    s_a = spell_accumulator(base)
    print(f"Base {base}, add 20: {s_a(20)}")
    print(f"Base {base}, add 30: {s_a(30)}")

    print("\nTesting enchantment factory...")
    e_f_a = enchantment_factory("Flaming")
    print(e_f_a("Sword"))

    e_f_b = enchantment_factory("Frozen")
    print(e_f_b("Shield"))

    print("\nTesting memory vault...")
    my_vault = memory_vault()
    print(my_vault['store']('secret', 42))
    print(my_vault['recall']('secret'))
    print(my_vault['recall']('unknown'))
