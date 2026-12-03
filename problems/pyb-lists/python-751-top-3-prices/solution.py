def top3(prices):
    ordered = sorted(prices, reverse=True)
    return ordered[:3]
