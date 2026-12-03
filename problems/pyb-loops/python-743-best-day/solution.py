def best_day(sales):
    best_i, best_v = 0, sales[0]
    for i, v in enumerate(sales):
        if v > best_v:
            best_i, best_v = i, v
    return (best_i + 1, best_v)
