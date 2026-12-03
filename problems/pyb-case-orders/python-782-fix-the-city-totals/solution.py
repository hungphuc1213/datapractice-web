def revenue_by_city(orders):
    totals = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            city = o["city"].strip().upper()
            totals[city] = totals.get(city, 0) + o["qty"] * o["price"]
    return {c: totals[c] for c in sorted(totals)}
