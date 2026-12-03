# Expected verdict: WA
# Bug: for an even count returns s[n // 2] only
# Bug (vi): khi số lượng chẵn chỉ trả về s[n // 2]
def median_price(prices):
    s = sorted(prices)
    return s[len(s) // 2]
