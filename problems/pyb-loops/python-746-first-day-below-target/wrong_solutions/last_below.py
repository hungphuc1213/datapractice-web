# Expected verdict: WA
# Bug: keeps looping: returns the last day below target
# Bug (vi): vẫn lặp tiếp: trả về ngày dưới mục tiêu cuối cùng
def first_below(sales, target):
    day = -1
    for i, s in enumerate(sales, start=1):
        if s < target:
            day = i
    return day
