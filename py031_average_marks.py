def calculate_average(marks):
    try:
        result =  sum(marks)/ len(marks)
        return result

    except ZeroDivisionError:
        return "No marks available"
                
 
print(calculate_average([80, 90, 70]))
print(calculate_average([50, 60]))
print(calculate_average([]))
print(calculate_average([0, 0, 0]))
