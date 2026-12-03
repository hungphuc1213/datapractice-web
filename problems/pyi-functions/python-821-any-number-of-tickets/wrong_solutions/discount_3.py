# Expected verdict: WA
# Bug: discount from 3 tickets
# Bug (vi): giảm giá từ 3 vé
def group_price(*prices):
    return round(sum(prices) * (0.9 if len(prices) >= 3 else 1))
