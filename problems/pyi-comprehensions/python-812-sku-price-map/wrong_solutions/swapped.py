# Expected verdict: WA
# Bug: keys and values swapped
# Bug (vi): đảo khóa và giá trị
def price_map(skus, prices):
    return dict(zip(prices, skus))
