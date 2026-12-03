def price_range(prices):
    low = min(prices)
    high = max(prices)
    return (low, high, high - low)
