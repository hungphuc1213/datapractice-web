def top_products(orders):
    revenue = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            revenue[o["product"]] = revenue.get(o["product"], 0) + o["qty"] * o["price"]
    ranked = sorted(revenue.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[:5]
