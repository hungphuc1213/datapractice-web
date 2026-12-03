# Expected verdict: WA
# Bug: returns the 0-based index (day 1 shows as 0)
# Bug (vi): trả về chỉ số bắt đầu từ 0 (ngày 1 thành 0)
def best_day(sales):
    best_i, best_v = 0, sales[0]
    for i, v in enumerate(sales):
        if v > best_v:
            best_i, best_v = i, v
    return (best_i, best_v)
