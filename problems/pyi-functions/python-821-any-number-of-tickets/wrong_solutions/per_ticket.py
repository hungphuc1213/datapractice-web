# Expected verdict: WA
# Bug: returns the average ticket price
# Bug (vi): trả về giá vé trung bình
def group_price(*prices):
    return round(sum(prices) / len(prices) * (0.9 if len(prices) >= 4 else 1))
