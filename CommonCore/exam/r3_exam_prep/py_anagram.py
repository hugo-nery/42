"""
Write a function that checks if two strings are anagrams.

They must contain exactly the same letters with the same quantity,
ignoring case and spaces.
"""

def anagram(s1: str, s2: str) -> bool:

    s1_list = [s for s in s1.lower() if s.isalpha()]
    s2_list = [s for s in s2.lower() if s.isalpha()]

    s1_list.sort()
    s2_list.sort()

    return s1_list == s2_list


if __name__ == "__main__":
    print("out:", anagram("listen", "Silent"))
    print("exp: True\n")

    print("out:", anagram("Triangle", "Integral"))
    print("exp: True\n")

    print("out:", anagram("Dormitory", "Dirty Room"))
    print("exp: True\n")

    print("out:", anagram("hello", "world"))
    print("exp: False\n")

    print("out:", anagram("", ""))
    print("exp: True\n")

    print("out:", anagram("abc", "abcc"))
    print("exp: False\n")
