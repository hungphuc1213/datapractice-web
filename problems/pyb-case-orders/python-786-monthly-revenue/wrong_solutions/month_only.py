# Expected verdict: WA
# Bug: uses o['order_date'][5:7] ('03'): fine for one year, but loses the year
# Bug (vi): dùng o['order_date'][5:7] ('03'): mất phần năm
def monthly_revenue(orders):
    totals = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            m = o["order_date"][5:7]
            totals[m] = totals.get(m, 0) + o["qty"] * o["price"]
    return {m: totals[m] for m in sorted(totals)}
