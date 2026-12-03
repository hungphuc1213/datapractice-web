# Expected verdict: WA
# Bug: adds the price only (forgets the quantity)
# Bug (vi): chỉ cộng đơn giá (quên số lượng)
def revenue_by_category(orders):
    totals = {}
    for o in orders:
        totals[o["category"]] = totals.get(o["category"], 0) + o["price"]
    return totals
