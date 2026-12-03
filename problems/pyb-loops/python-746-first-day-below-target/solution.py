def first_below(sales, target):
    for i, s in enumerate(sales, start=1):
        if s < target:
            return i
    return -1
