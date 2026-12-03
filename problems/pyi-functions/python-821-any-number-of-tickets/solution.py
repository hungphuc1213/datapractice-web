def group_price(*prices):
    total = sum(prices)
    if len(prices) >= 4:
        total = total * 0.9
    return round(total)
