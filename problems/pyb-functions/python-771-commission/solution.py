def commission(amount):
    return round(amount * 0.05)


def commissions(sales):
    return [commission(s) for s in sales]
