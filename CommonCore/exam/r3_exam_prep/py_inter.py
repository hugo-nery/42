"""
Write a function that returns a string with the characters that appear
in both strings, without repetitions.

Characters are added in the order they appear in the first string.

"""

def inter(s1: str, s2: str) -> str:
    res_dict = {c:"" for c in s1 if c in s2}
    return "".join(res_dict)


if __name__ == "__main__":
    print("out:", inter("hello", "world"))
    print("exp: lo\n")

    print("out:", inter("banana", "band"))
    print("exp: ban\n")

    print("out:", inter("abcabc", "bc"))
    print("exp: bc\n")

    print("out:", inter("abc", "xyz"))
    print("exp: \n")

    print("out:", inter("", "abc"))
    print("exp: \n")
