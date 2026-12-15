class Library:
    def __init__(self):
        self.available_books = 50

    def borrow_books(self, quantity):
        if 0 < quantity <= self.available_books:
            self.available_books -= quantity
            return True
        return False

    def display(self):
        print(f"{self.available_books} books remaining")


library = Library()

while True:
    try:
        quantity = int(input("Enter Number of Books to Borrow: "))
        if library.borrow_books(quantity):
            library.display()
            break
        else:
            print("Reject")
    except ValueError:
        print("Reject")
