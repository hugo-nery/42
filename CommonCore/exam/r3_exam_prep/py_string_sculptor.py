"""
Write a function that transforms a string by alternating the case of
alphabetic characters only.
Non-alphabetic characters remain unchanged and are NOT counted in the
alternation index.
The first alphabetic character should
be lowercase, the second uppercase, etc.
"""

def string_sculptor(text: str) -> str:

    res = ""
    i = 0
    for c in text:
        if c.isalpha():
            c = c.upper() if i % 2 else c.lower()
            i += 1
        res += c
    return res


if __name__ == "__main__":
    print("out:", string_sculptor("hello"))
    print("exp: hElLo\n")

    print("out:", string_sculptor("Hello World"))
    print("exp: hElLo WoRlD\n")

    print("out:", string_sculptor("   hello   "))
    print("exp:    hElLo   \n")

    print("out:", string_sculptor("abc123def"))
    print("exp: aBc123DeF\n")

    print("out:", string_sculptor("Python3.9!"))
    print("exp: pYtHoN3.9!\n")

    print("out:", string_sculptor(""))
    print("exp: ''\n")
