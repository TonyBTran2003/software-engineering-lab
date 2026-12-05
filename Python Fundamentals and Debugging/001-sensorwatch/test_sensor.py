from sensor import calculate_average, get_status, get_max_temperature

assert calculate_average([10, 11]) == 10.5
assert calculate_average([5, 5 , 5]) == 5.0
assert calculate_average([]) == 0.0
assert calculate_average([-10, -5]) == -7.5
assert calculate_average([25]) == 25.0

# Testing get_status

assert get_status(19) == "COLD"
assert get_status(20) == "NORMAL"
assert get_status(21) == "NORMAL"
assert get_status(29) == "NORMAL"
assert get_status(30) == "ALERT"
assert get_status(31) == "ALERT"


assert get_max_temperature([21, 25, 30]) == 30
assert get_max_temperature([30, 25, 21]) == 30
assert get_max_temperature([-10, -5, -20]) == -5
assert get_max_temperature([7, 7, 7]) == 7
assert get_max_temperature([25]) == 25
assert get_max_temperature([21.5, 25.8, 23.2]) == 25.8
assert get_max_temperature([]) is None
print("All tests passed!")