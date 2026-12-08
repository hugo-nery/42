#Authorized: nonlocal

from collections.abc import Callable

def mage_counter() -> Callable:
    c: int = 0
    def counter() -> int:
        c += 1
        return c
    return counter

# def spell_accumulator(initial_power: int) -> Callable: pass
# def enchantment_factory(enchantment_type: str) -> Callable: pass
# def memory_vault() -> dict[str, Callable]: pass





if __name__ == "__main__":
    
    print(mage_counter()())
    print(mage_counter()())
    print(mage_counter()())
    print(mage_counter()())
    print(mage_counter()())

