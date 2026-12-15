def new_price(price, discount):
    newPrice = price - price * (discount/100)
    return newPrice, f'{newPrice:.02f} DKK'