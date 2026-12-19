def safe_divide(a, b):
    try:
        result = a/b
        return result
    except ZeroDivisionError:
        return "Cannot Divide by Zero"


print(safe_divide(20, 4))
print(safe_divide(10, 0))
print(safe_divide(0, 5))
