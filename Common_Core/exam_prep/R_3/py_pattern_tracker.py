"""
Write a function that counts the number of valid consecutive digit pairs
in a string. A valid pair consists of two adjacent digits where the second
digit is exactly one greater than the first.
A 9 followed by a 0 is NOT a valid pair.
"""

def pattern_tracker(text: str) -> int:

    pair_count = 0

    for i in range(len(text) - 1):
        if (text[i].isdecimal() and text[i + 1].isdecimal()
            and (int(text[i]) + 1 == int(text[i + 1]))):
            pair_count += 1
    return pair_count


if __name__ == "__main__":
    print("out:", pattern_tracker("123"))
    print("exp: 2\n")

    print("out:", pattern_tracker("12a34"))
    print("exp: 2\n")

    print("out:", pattern_tracker("987654321"))
    print("exp: 0\n")

    print("out:", pattern_tracker("01234567"))
    print("exp: 7\n")

    print("out:", pattern_tracker("abc"))
    print("exp: 0\n")

    print("out:", pattern_tracker("1a2b3c4"))
    print("exp: 0\n")

    print("out:", pattern_tracker("112233"))
    print("exp: 2\n")
