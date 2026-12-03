# Expected verdict: WA
# Bug: forgets to round
# Bug (vi): quên làm tròn
def with_vat(prices):
    return [p * 1.1 for p in prices]
