def monthly_revenue(orders):
    totals = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            month = o["order_date"][:7]
            totals[month] = totals.get(month, 0) + o["qty"] * o["price"]
    return {m: totals[m] for m in sorted(totals)}
