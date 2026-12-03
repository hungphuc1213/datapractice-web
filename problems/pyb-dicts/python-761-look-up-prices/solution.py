def lookup_prices(price_list, skus):
    prices = []
    for s in skus:
        prices.append(price_list.get(s, 0))
    return prices
