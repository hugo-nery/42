"""
Write a function that converts a number from one base to another.
Support bases from 2 to 36 inclusive.
Use digits 0-9 and letters A-Z for values 10-35.
Return "ERROR" for invalid inputs.
"""

def number_base_converter(number: str, from_base: int, to_base: int) -> str:

    if (from_base < 2 or from_base > 36
        or to_base < 2 or to_base > 36 or not number.isalnum()):
        return "ERROR"

    number = number.upper()
    alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    for c in number:
        if c not in alphabet[:from_base]:
            return "ERROR"

    val = 0
    for c in number:
        num = alphabet.index(c)
        val = (val * from_base) + num

    if val == 0:
        return "0"

    digits:list = []
    while val > 0:
        resto = val % to_base
        digits.append(alphabet[resto])
        val //= to_base

    digits.reverse()
    return "".join(n for n in digits)


if __name__ == "__main__":
    print("out:", number_base_converter("1010", 2, 10))
    print("exp: 10\n")

    print("out:", number_base_converter("FF", 16, 10))
    print("exp: 255\n")

    print("out:", number_base_converter("255", 10, 16))
    print("exp: FF\n")

    print("out:", number_base_converter("123", 10, 2))
    print("exp: 1111011\n")

    print("out:", number_base_converter("Z", 36, 10))
    print("exp: 35\n")

    print("out:", number_base_converter("35", 10, 36))
    print("exp: Z\n")

    print("out:", number_base_converter("123", 1, 10))
    print("exp: ERROR\n")

    print("out:", number_base_converter("G", 16, 10))
    print("exp: ERROR\n")