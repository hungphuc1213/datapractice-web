def revenue_by_category(orders):
    totals = {}
    for o in orders:
        amount = o["qty"] * o["price"]
        totals[o["category"]] = totals.get(o["category"], 0) + amount
    return totals
