# Expected verdict: WA
# Bug: assigns the line amount instead of adding to the total
# Bug (vi): gán thành tiền của dòng thay vì cộng dồn
def revenue_by_category(orders):
    totals = {}
    for o in orders:
        totals[o["category"]] = o["qty"] * o["price"]
    return totals
