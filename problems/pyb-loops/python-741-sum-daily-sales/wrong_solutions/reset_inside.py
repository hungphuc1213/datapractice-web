# Expected verdict: WA
# Bug: sets total = 0 inside the loop: only the last day is kept
# Bug (vi): đặt total = 0 trong vòng lặp: chỉ còn ngày cuối
def total_sales(sales):
    for s in sales:
        total = 0
        total += s
    return total
