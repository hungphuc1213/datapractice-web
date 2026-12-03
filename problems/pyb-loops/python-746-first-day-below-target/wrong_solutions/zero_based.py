# Expected verdict: WA
# Bug: returns the 0-based position
# Bug (vi): trả về vị trí bắt đầu từ 0
def first_below(sales, target):
    for i, s in enumerate(sales):
        if s < target:
            return i
    return -1
