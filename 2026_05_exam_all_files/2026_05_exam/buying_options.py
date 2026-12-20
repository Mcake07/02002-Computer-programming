def buying_options(prices, amount):
    out = {}
    for item,price in prices.items():
        out[item] = int(amount/price)
    return out