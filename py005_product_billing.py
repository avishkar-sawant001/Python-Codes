class Product:

    def __init__(self, name, product_id, price, quantity):
        self.name = name
        self.product_id = product_id
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity

    def calculate_discount(self):
        total = self.calculate_total()

        if total >= 5000:
            return total * 0.20
        elif total >= 1000:
            return total * 0.10
        else:
            return 0

    def calculate_final_price(self):
        return self.calculate_total() - self.calculate_discount()

    def display_details(self):
        print("\n----- PRODUCT BILL -----")
        print("Product Name :", self.name)
        print("Product ID :", self.product_id)
        print("Price :", self.price)
        print("Quantity :", self.quantity)
        print("Total Price :", self.calculate_total())
        print("Discount :", self.calculate_discount())
        print("Final Price :", self.calculate_final_price())


# Reusable integer validation function
def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))

            if value > 0:
                return value

            print("Value must be greater than 0!")

        except ValueError:
            print("Please enter a valid whole number!")


# Reusable price validation function
def get_price():
    while True:
        try:
            price = float(input("Enter Product Price : "))

            if price > 0:
                return price

            print("Price must be greater than 0!")

        except ValueError:
            print("Please enter a valid price!")


def get_input():

    while True:
        name = input("Enter Product Name : ").strip()

        if name:
            break

        print("Product name cannot be empty!")

    product_id = get_positive_integer("Enter Product ID : ")
    price = get_price()
    quantity = get_positive_integer("Enter Product Quantity : ")

    return name, product_id, price, quantity


# Store products in a list
products = []

# Collect 3 products
for i in range(3):

    print(f"\nEnter Details for Product {i + 1}")

    name, product_id, price, quantity = get_input()

    product = Product(name, product_id, price, quantity)

    products.append(product)

# Display all product bills
print("\n========== PRODUCT DETAILS ==========")

for product in products:
    product.display_details()
