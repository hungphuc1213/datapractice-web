def average_sales(sales):
    total = 0
    for s in sales:
        total += s
    return round(total / (len(sales) - 1))
