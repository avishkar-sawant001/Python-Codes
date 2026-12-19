def get_quantity(max_stock =50):
    while True:
        try:
            quantity = int(input("Enter Quantity :"))
            if max_stock >= quantity > 0:
                return quantity
            else:
                print(f"Only {max_stock} products are available.")
        except ValueError:
            print("Enter Integer Value!!!")

print(get_quantity(50))
