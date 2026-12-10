"""
Write a function that checks if the brackets in a string are valid.

A string is valid if every opening bracket has a matching closing bracket
in the correct order.

Allowed brackets: (), [], {}
"""


def bracket_validator(s: str) -> bool:
    op = ["(", "[", "{"]
    cl = [")", "]", "}"]

    stack = []
    for l in s:
        if l in cl:
            if not stack or stack[-1] != op[cl.index(l)]:
                return False
            stack.pop()

        if l in op:
            stack.append(l)

        # print(l, stack)

    if stack:
        return False
    return True


if __name__ == "__main__":

    print("()", bracket_validator("()"))
    print("()[]{}", bracket_validator("()[]{}"))
    print("(]", bracket_validator("(]"))
    print("([)]", bracket_validator("([)]"))
    print("{[]}", bracket_validator("{[]}"))
    print("hello(world)", bracket_validator("hello(world)"))
    print("((())", bracket_validator("((())"))
    print("''", bracket_validator(""))
    print("()", bracket_validator("()"))