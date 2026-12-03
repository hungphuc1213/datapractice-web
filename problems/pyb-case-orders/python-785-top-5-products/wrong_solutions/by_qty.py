# Expected verdict: WA
# Bug: ranks by quantity sold
# Bug (vi): xếp theo số lượng bán
def top_products(orders):
    qty, revenue = {}, {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            qty[o["product"]] = qty.get(o["product"], 0) + o["qty"]
            revenue[o["product"]] = revenue.get(o["product"], 0) + o["qty"] * o["price"]
    ranked = sorted(qty, key=lambda p: (-qty[p], p))[:5]
    return [(p, revenue[p]) for p in ranked]
