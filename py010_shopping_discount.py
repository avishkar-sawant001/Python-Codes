class ShoppingBill:
    def __init__(self,purchase_amount):
        self.purchase_amount = purchase_amount
        
    def calculate_discount(self):
        if self.purchase_amount < 1000:
            return 0
        elif 1000 <= self.purchase_amount < 5000:
            return self.purchase_amount * 0.10
        else:
            return self.purchase_amount * 0.20

    def final_bill(self):
        return self.purchase_amount - self.calculate_discount()     

    def display(self):
        print("\n-----SHOPING BILL-----")
        print("Purches Amount : Rs.",self.purchase_amount)
        print("Discount Amount : Rs.",self.calculate_discount())
        print("Final Bill :",self.final_bill())

while True:
    try:
       purchase_amount = int(input("Enter Purchase Amount :"))
       if purchase_amount > 0:
           break
       else:
            print("Invalid Input!!!")
    except ValueError:
        print("Invalid Input!!!")
       
obj1 = ShoppingBill(purchase_amount)
obj1.display()
