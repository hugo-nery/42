"""
Write a function that checks if a string is a palindrome,
ignoring spaces and case, only consider alphabetic characters
for the comparison.
"""

def echo_validator(text: str) -> bool:
    cleaned = [c.lower() for c in text if c.isalpha()]
    if not cleaned:
        return False
    return cleaned == cleaned[::-1]


if __name__ == "__main__":

    print("out:", echo_validator("123"))
    print("exp: True?False\n")

    print("out:", echo_validator("racecar"))
    print("exp: True\n")
    
    print("out:", echo_validator("A man a plan a canal Panama"))
    print("exp: True\n")
    
    print("out:", echo_validator("race a car"))
    print("exp: False\n")
    
    print("out:", echo_validator("Was it a car or a cat I saw"))
    print("exp: True\n")
    
    print("out:", echo_validator("hello"))
    print("exp: False\n")
    
    print("out:", echo_validator("Madam Im Adam"))
    print("exp: True\n")
    
    print("out:", echo_validator("madam"))
    print("exp: True\n")
    
    print("out:", echo_validator("Able was I ere I saw Elba"))
    print("exp: True\n")
    
    print("out:", echo_validator(""))
    print("exp: False\n")