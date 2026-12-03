# Expected verdict: WA
# Bug: sorts ascending: the 5 weakest products
# Bug (vi): sắp tăng dần: 5 sản phẩm yếu nhất
def top_products(orders):
    revenue = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            revenue[o["product"]] = revenue.get(o["product"], 0) + o["qty"] * o["price"]
    return sorted(revenue.items(), key=lambda kv: (kv[1], kv[0]))[:5]
