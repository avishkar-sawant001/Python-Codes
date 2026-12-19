def get_marks():
    while True:
        try:
            marks = int(input("Enter marks Between 0 to 100 :"))
            if marks >= 0 and marks <= 100:
                return marks
            else:
                print("Enter the Marks in Valid Range!!!")
        except ValueError:
            print("Enter the Valid integer Marks!!!")
    
print(get_marks())
