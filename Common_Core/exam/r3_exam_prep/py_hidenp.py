"""
Write a function that checks if the string 'small' is a subsequence
of 'big'. A subsequence means all characters of 'small' appear in 'big'
in the same order, but not necessarily consecutively.

Function is case-sensitive.

"""

def hidenp(small: str, big: str) -> bool:

    if not small:
        return True

    i = 0
    for b in big:
        if b == small[i]:
            i += 1
            if i == len(small):
                return True

    return False


if __name__ == "__main__":

    print("out:", hidenp("abc", "abac"))
    print("exp: True\n")

    print("out:", hidenp("abc", "a1b2c3"))
    print("exp: True\n")

    print("out:", hidenp("ace", "abcde"))
    print("exp: True\n")

    print("out:", hidenp("aec", "abcde"))
    print("exp: False\n")

    print("out:", hidenp("", "abc"))
    print("exp: True\n")

    print("out:", hidenp("abc", "ab"))
    print("exp: False\n")

    print("out:", hidenp("aaaa", "aaa"))
    print("exp: False\n")

    print("out:", hidenp("sing","subsequence testing"))
    print("exp: True\n")