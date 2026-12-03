# Expected verdict: WA
# Bug: top_category = category of the single biggest order
# Bug (vi): top_category = nhóm của đơn lớn nhất
def customer_profiles(orders):
    result = {}
    for c in sorted({o["customer"] for o in orders}):
        mine = [o for o in orders if o["customer"] == c]
        top = max(mine, key=lambda o: o["amount"])["category"]
        result[c] = {"orders": len(mine), "total": sum(o["amount"] for o in mine), "top_category": top}
    return result
