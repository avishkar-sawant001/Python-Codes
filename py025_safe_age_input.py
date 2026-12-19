def get_age():
    while True:
        try:
            age = int(input("Enter your Age :"))
            if 0 < age <= 120:
                return age
            else:
                print("What ? This is your Age !!!")
        except ValueError:
            print("Enter Valid Age!!!")
print("Age :",get_age())
