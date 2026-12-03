# Expected verdict: WA
# Bug: uses >=: returns the last best day instead of the first
# Bug (vi): dùng >=: trả về ngày tốt nhất cuối cùng thay vì đầu tiên
def best_day(sales):
    best_i, best_v = 0, sales[0]
    for i, v in enumerate(sales):
        if v >= best_v:
            best_i, best_v = i, v
    return (best_i + 1, best_v)
