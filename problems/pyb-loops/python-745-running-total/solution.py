def running_total(sales):
    result = []
    total = 0
    for s in sales:
        total += s
        result.append(total)
    return result
