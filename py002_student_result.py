class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks = []

    def add_marks(self, mark):
        if 0 <= mark <= 100:
            self.marks.append(mark)
        else:
            raise ValueError("Marks must be between 0 and 100.")

    def calculate_total(self):
        return sum(self.marks)

    def calculate_percentage(self):
        if not self.marks:
            return None

        max_marks = len(self.marks) * 100
        return (self.calculate_total() / max_marks) * 100

    def calculate_grade(self):
        if not self.marks:
            return "Not Evaluated"

        percentage = self.calculate_percentage()

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "Fail"

    def display_result(self):
        print("\n----- STUDENT RESULT -----")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)

        if not self.marks:
            print("Marks: []")
            print("Grade: Not Evaluated")
            return

        total = self.calculate_total()
        percentage = self.calculate_percentage()
        grade = self.calculate_grade()
        max_marks = len(self.marks) * 100

        print("Marks:", self.marks)
        print("Total Marks:", total)
        print("Maximum Marks:", max_marks)
        print("Percentage: {:.2f}%".format(percentage))
        print("Grade:", grade)


def create_student(student_no):
    print(f"\nEnter Details for Student {student_no}")

    # Name Validation
    while True:
        name = input("Enter Student Name: ").strip()
        if name:
            break
        print("Name cannot be empty!")

    # Roll Number Validation
    while True:
        try:
            roll_no = int(input("Enter Roll Number: "))
            if roll_no > 0:
                break
            print("Roll Number must be positive!")
        except ValueError:
            print("Enter a valid Roll Number!")

    student = Student(name, roll_no)

    # Number of Subjects
    while True:
        try:
            num_subjects = int(input("Enter Number of Subjects: "))
            if num_subjects >= 0:
                break
            print("Number of subjects cannot be negative!")
        except ValueError:
            print("Enter a valid number!")

    # Marks Input
    for i in range(num_subjects):
        while True:
            try:
                mark = int(input(f"Enter Mark {i + 1}: "))
                student.add_marks(mark)
                break
            except ValueError as e:
                print(e)

    return student


# Create Two Student Objects
student1 = create_student(1)
student2 = create_student(2)

# Display Results
print("\n========== RESULTS ==========")
student1.display_result()
student2.display_result()
