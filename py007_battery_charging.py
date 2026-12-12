class MobileBattery:

    def __init__(self):
        self.battery_level = 30    # Initial battery level

    def charge_battery(self, charge_amount):
        self.battery_level += charge_amount

        # Battery should not exceed 100%
        if self.battery_level > 100:
            self.battery_level = 100

    def display(self):
        print("Updated Battery Level :", self.battery_level, "%")


while True:
    try:
        charge_amount = int(input("Enter charged battery percentage: "))

        # Reject zero and negative values
        if charge_amount > 0:
            break
        else:
            print("Charging percentage must be greater than 0!")

    except ValueError:
        print("Enter a valid whole number!")


obj1 = MobileBattery()
obj1.charge_battery(charge_amount)
obj1.display()
