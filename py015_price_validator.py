class PriceValidator:

    def validate_price(self, price):
        if isinstance(price, (int, float)) and price > 0:
            return True
        return False


price = -100

obj = PriceValidator()
print(obj.validate_price(price))
