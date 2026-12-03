# Expected verdict: WA
# Bug: loops over sales[1:]: the first day is missing
# Bug (vi): duyệt sales[1:]: thiếu ngày đầu tiên
def total_sales(sales):
    total = 0
    for s in sales[1:]:
        total += s
    return total
