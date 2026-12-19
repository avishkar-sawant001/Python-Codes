def filter_even(lists):
    even = [result for result in lists if result % 2 == 0]
    return even

lists = [10, 15, 20, 25, 30, 35, 40]
print(filter_even(lists))
 
