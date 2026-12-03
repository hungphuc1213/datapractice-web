# Expected verdict: WA
# Bug: keeps months in order of first appearance
# Bug (vi): giữ tháng theo thứ tự xuất hiện đầu tiên
def monthly_revenue(orders):
    totals = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            totals[o["order_date"][:7]] = totals.get(o["order_date"][:7], 0) + o["qty"] * o["price"]
    return totals
