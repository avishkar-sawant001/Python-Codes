def filter_positive(numbers):
    return [number for number in numbers if number > 0]

numbers = [-10, 20, -5, 0, 15, 30, -2]
print(filter_positive(numbers))

