"""
Write a function that creates a Caesar cipher by shifting letters in a
string by a given amount.
Non-alphabetic characters should remain unchanged.
The shift can be negative (shift left).
"""

def whisper_cipher(text: str, shift: int) -> str:

    shift %= 26

    if shift == 0:
        return text
    
    res = []
    for c in text:
        if 'a' <= c <= 'z' or 'A' <= c <= 'Z':
            if ((c.isupper() and ord(c) + shift > 90) or
                (c.islower() and ord(c) + shift > 122)):
                c = chr(ord(c) - 26 + shift)
            else:
                c = chr(ord(c) + shift)
        res.append(c)
    return "".join(res)


if __name__ == "__main__":

    print("out:", whisper_cipher("def", -3))
    print("exp: abc\n")

    print("out:", whisper_cipher("hello", 29))
    print("exp: khoor\n")

    print("out:", whisper_cipher("Hello World!", 1))
    print("exp: Ifmmp Xpsme!\n")

    print("out:", whisper_cipher("xyz", 3))
    print("exp: abc\n")

    print("out:", whisper_cipher("ABC123def", 5))
    print("exp: FGH123ijk\n")

    print("out:", whisper_cipher("", 10))
    print("exp: \n")

    print("out:", whisper_cipher("abc", -3))
    print("exp: xyz\n")
