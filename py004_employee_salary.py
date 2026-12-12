class Employee:
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def calculate_bonus(self):
        if self.salary >= 50000:
            return self.salary * 0.20
        else:
            return self.salary * 0.10

    def calculate_total_salary(self):
        bonus = self.calculate_bonus()
        return self.salary + bonus

    def display_details(self):
        print("\n----- EMPLOYEE DETAILS -----")
        print("Name:", self.name)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)
        print("Bonus:", self.calculate_bonus())
        print("Total Salary:", self.calculate_total_salary())


# Employee 1 Input Validation
while True:
    name1 = input("Enter Employee 1 Name: ")
    if name1.strip():
        break
    print("Name cannot be empty!")

while True:
    try:
        employee_id1 = int(input("Enter Employee 1 ID: "))
        if employee_id1 > 0:
            break
        print("ID must be positive!")
    except ValueError:
        print("Please enter a valid integer!")

while True:
    try:
        salary1 = int(input("Enter Employee 1 Salary: "))
        if salary1 >= 0:
            break
        print("Salary cannot be negative!")
    except ValueError:
        print("Please enter a valid number!")


# Employee 2 Input Validation
while True:
    name2 = input("Enter Employee 2 Name: ")
    if name2.strip():
        break
    print("Name cannot be empty!")

while True:
    try:
        employee_id2 = int(input("Enter Employee 2 ID: "))
        if employee_id2 > 0:
            break
        print("ID must be positive!")
    except ValueError:
        print("Please enter a valid integer!")

while True:
    try:
        salary2 = int(input("Enter Employee 2 Salary: "))
        if salary2 >= 0:
            break
        print("Salary cannot be negative!")
    except ValueError:
        print("Please enter a valid number!")


# Create Objects
emp1 = Employee(name1, employee_id1, salary1)
emp2 = Employee(name2, employee_id2, salary2)

# Display Details
emp1.display_details()
emp2.display_details()
