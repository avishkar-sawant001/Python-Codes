class StudyTimer:

    def __init__(self, user_time):
        self.user_time = user_time
        self.initial_studytime = 10

    def add_time(self):
        self.initial_studytime += self.user_time

    def display(self):
        print("Current Study Time :", 10)
        print("Your Entered Study Time Minutes :", self.user_time)
        print("Now your Updated Study Time :", self.initial_studytime)


while True:
    try:
        user_time = int(input("Enter minutes to add in Study time : "))

        if user_time > 0:
            break
        else:
            print("Time should be positive!!")

    except ValueError:
        print("Please enter valid time!!")


obj1 = StudyTimer(user_time)
obj1.add_time()      # Update study time
obj1.display()       # Display results
