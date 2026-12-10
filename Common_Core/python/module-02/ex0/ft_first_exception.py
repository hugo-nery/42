# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_first_exception.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: hde-albu <hde-albu@student.42porto.com>     +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/24 17:15:38 by hde-albu           #+#    #+#             #
#   Updated: 2026/06/25 16:38:54 by hde-albu          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def input_temperature(temp_str: str) -> int:
    return (int(temp_str))


def test_temperature() -> None:
    my_temp = "25"
    print(f"\nInput data is '{my_temp}'")
    try:
        temp_int = input_temperature(my_temp)
        print(f"Temperature is now {temp_int}°C")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")

    my_temp = "abc"
    print(f"\nInput data is '{my_temp}'")
    try:
        temp_int = input_temperature(my_temp)
        print(f"Temperature is now {temp_int}°C")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()
    print("\nAll tests completed - program didn't crash!")
