test_dict = {
    'a': 10,
    'b': 20,
    'c': 10,
    'd': 30,
    'e': 10
}

value_to_check = int(input("Enter the value to find its frequency: "))

frequency = list(test_dict.values()).count(value_to_check)

print(f"Frequency of {value_to_check} is:;", frequency)