class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks = []

    def add_marks(self):
        print("\nEnter 5 Subject Marks:")

        for i in range(5):
            while True:
                try:
                    mark = int(input(f"Enter Mark {i + 1}: "))

                    if 0 <= mark <= 100:
                        self.marks.append(mark)
                        break
                    else:
                        print("Error: Marks must be between 0 and 100.")

                except ValueError:
                    print("Error: Please enter a valid integer.")

    def calculate_total(self):
        return sum(self.marks)

    def calculate_percentage(self):
        total = self.calculate_total()
        return (total / 500) * 100

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            return 'A+'
        elif percentage >= 80:
            return 'A'
        elif percentage >= 70:
            return 'B'
        elif percentage >= 60:
            return 'C'
        elif percentage >= 40:
            return 'D'
        else:
            return 'Fail'

    def display_result(self):
        total = self.calculate_total()
        percentage = self.calculate_percentage()
        grade = self.calculate_grade()

        print("\n----- STUDENT RESULT -----")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)
        print("Total Marks:", total)
        print("Percentage: {:.2f}%".format(percentage))
        print("Grade:", grade)


 # Name Validation
while True:
    name = input("Enter Student Name: ").strip()

    if name:
        break
    else:
        print("Name cannot be empty.")

# Roll Number Validation
while True:
    roll_no = input("Enter Roll Number: ").strip()

    if roll_no:
        break
    else:
        print("Roll Number cannot be empty.")

student = Student(name, roll_no)

student.add_marks()
student.display_result()
