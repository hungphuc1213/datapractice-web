# Expected verdict: WA
# Bug: uses round(): 1250.3 cups becomes 1250, which does not cover the cost
# Bug (vi): dùng round(): 1250.3 ly thành 1250, chưa đủ bù chi phí
def break_even(fixed_cost, price, unit_cost):
    return round(fixed_cost / (price - unit_cost))
