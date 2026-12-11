"""
Write a function that sorts a list of strings according to multiple criteria:
1. Primary sort: By string length (shortest first)
2. Secondary sort: ASCII order, except letters are compared case-insensitively
   (for strings of same length)
3. Tertiary sort: By number of vowels (ascending, for same length and lexically equal)
4. Equal strings will appear in the same order as in the input list.

Forbidden functions: sorted(), list.sort()

The function should return the sorted list.

Your function must handle:
  - Empty strings and empty lists
  - Mixed case strings (treat as lowercase for sorting)
  - Special characters (ignore for vowel counting)

"""

def cryptic_sorter(strings: list[str]) -> list[str]:

    for s in range(len(strings)):

        for i in range(len(strings) - s - 1):

            if len(strings[i]) > len(strings[i + 1]):
                temp = strings[i + 1]
                strings[i + 1] = strings[i]
                strings[i] = temp

            elif (len(strings[i]) == len(strings[i + 1]) and
                  strings[i].lower() > strings[i + 1].lower()):
                temp = strings[i + 1]
                strings[i + 1] = strings[i]
                strings[i] = temp

    return strings

if __name__ == "__main__":
    print("\033c")
    print(cryptic_sorter(["elephant","apple","cat","banana","dog"]))
    print("['cat', 'dog', 'apple', 'banana', 'elephant']")

    print()
    print(cryptic_sorter(["aaa","bbb","AAA","BBB"]))
    print("['aaa', 'AAA', 'bbb', 'BBB']")

    print()
    print(cryptic_sorter(["hello","world","hi","test"]))
    print("['hi', 'test', 'hello', 'world']")

    print()
    print(cryptic_sorter([]))
    print("[]")

    print()
    print(cryptic_sorter([""]))
    print("['']")