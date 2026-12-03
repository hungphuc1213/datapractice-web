# Expected verdict: WA
# Bug: divides by len(sales) - 1
# Bug (vi): chia cho len(sales) - 1
def average_sales(sales):
    if len(sales) == 0:
        return 0
    total = 0
    for s in sales:
        total += s
    return round(total / (len(sales) - 1)) if len(sales) > 1 else total
