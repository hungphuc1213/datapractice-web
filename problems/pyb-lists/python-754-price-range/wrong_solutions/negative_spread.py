# Expected verdict: WA
# Bug: computes low - high (negative)
# Bug (vi): tính low - high (số âm)
def price_range(prices):
    return (min(prices), max(prices), min(prices) - max(prices))
