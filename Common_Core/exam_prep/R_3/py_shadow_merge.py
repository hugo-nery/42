"""
Write a function that merges two sorted lists into one sorted list.

"""

def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    return sorted(list1 + list2)


if __name__ == "__main__":

    print("\nout:", shadow_merge([1,3,5], [2,4,6]))
    print("exp: [1, 2, 3, 4, 5, 6]\n")
    print("out:", shadow_merge([1,2,3], [4,5,6]))
    print("exp: [1, 2, 3, 4, 5, 6]\n")
    print("out:", shadow_merge([1], [2,3,4]))
    print("exp: [1, 2, 3, 4]\n")
    print("out:", shadow_merge([], [1,2,3]))
    print("exp: [1, 2, 3]\n")
    print("out:", shadow_merge([1,1,2], [1,3,3]))
    print("exp: [1, 1, 1, 2, 3, 3]\n")