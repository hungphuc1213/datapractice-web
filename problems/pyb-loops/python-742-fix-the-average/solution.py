def average_sales(sales):
    if len(sales) == 0:
        return 0
    total = 0
    for s in sales:
        total += s
    return round(total / len(sales))
