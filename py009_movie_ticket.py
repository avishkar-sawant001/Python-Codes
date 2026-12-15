class MovieTicket:
    def __init__(self,age,price):
        self.age = age
        self.price = price
        
    def calculate_price(self): 
        if self.age < 12:
             self.price = 100
        elif self.age >= 12 and self.age <= 59:
            self.price = 200
        elif self.age >= 60:
            self.price = 150
        else:
            print("Invalid Input!!")

    def display(self):
        print("\n-----MOVIE TICKET-----")
        print("Customer Age :",self.age)
        print("Ticket Price :",self.price)

while True:
    try:
        age = int(input("Enter Customer age :"))
        if age > 0:
            break
        else:
            print("Enter valid Age Bro!!!")
    except ValueError:
        print("Enter valid Age Bro!!!")
obj1 = MovieTicket(age,0)
obj1.calculate_price()
obj1.display()
 
