prices = [100, 500, 1200, 2500, 800, 3000]

def filter_price(prices, min_price=1000):
    return [price for price in prices if price >= min_price]

print(filter_price(prices))
    
