class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width

    def calculate_perimeter(self):
        return 2 * (self.length + self.width)

    def display_details(self):
        print("Legnth of Rectangle :",self.length)
        print("Width of Rectangle :",self.width)
        print("Area:", self.calculate_area())
        print("Perimeter:", self.calculate_perimeter())


# Input
length = int(input("Enter the Length of Rectangle: "))
width = int(input("Enter the Width of Rectangle: "))

# Object Creation
rect1 = Rectangle(length, width)

# Display Results
rect1.display_details()

#second object
rect2 = Rectangle(length,width)
rect2.display_details()
