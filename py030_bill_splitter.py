def split_bill(total_bill, people):
    try:
        result = total_bill / people
        return result
    except ZeroDivisionError:
        return "Cannot split bill among zero people"
    
print(split_bill(1000, 5))
print(split_bill(500, 2))
print(split_bill(1000, 0))
print(split_bill(0, 5))
