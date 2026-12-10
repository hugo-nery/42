"""
Write a function that determines if two strings are 
permutations of each other.
Case sensitive.
Whitespace and punctuation count as regular characters.
Empty strings are permutations of each other.
"""

def string_permutation_checker(s1: str, s2: str) -> bool:

    if not s1 and not s2:
        return True

    s1_list = [_ for _ in s1]
    s2_list = [_ for _ in s2]

    s1_list.sort()
    s2_list.sort()

    print(f"'{s1_list}'\n'{s2_list}'")

    return s1_list == s2_list


if __name__ == "__main__":

    print("out:", string_permutation_checker("abc", "bca"))
    print("exp: True\n")

    print("out:", string_permutation_checker("abc", "def"))
    print("exp: False\n")

    print("out:", string_permutation_checker("liSten", "Silent"))
    print("exp: True\n")

    print("out:", string_permutation_checker("hello", "bello"))
    print("exp: False\n")

    print("out:", string_permutation_checker("", ""))
    print("exp: True\n")

    print("out:", string_permutation_checker("a", ""))
    print("exp: False\n")

    print("out:", string_permutation_checker("Abc", "abc"))
    print("exp: False\n")

    print("out:", string_permutation_checker("a gentleman","elegant man"))
    print("exp: True\n")
