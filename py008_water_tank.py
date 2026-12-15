class WaterTank:
    def __init__(self):
        self.water_level = 100

    def consume_water(self,amount):
        if amount > self.water_level:
            print("Water Tank Capacity is 100 litre!!")
        else:
            self.water_level -= amount
            return self.water_level
    
    def display(self):
        print("Current Water Level :",100,"litre")
        print("Remaining Water Level :",self.water_level,"litre")

while True:
    try:
        amount = int(input("Enter Water Consuption :"))
        if amount > 0:
            break
        else:
            print("Enter how much you used water Today!!")
    except ValueError:
        print("Enter how much you used water Today!!")

obj1 = WaterTank()
obj1.consume_water(amount)
obj1.display()
