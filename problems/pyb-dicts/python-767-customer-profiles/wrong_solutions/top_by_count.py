# Expected verdict: WA
# Bug: top_category = category bought most often, not with the highest spend
# Bug (vi): top_category = nhóm mua nhiều lần nhất, không phải chi nhiều tiền nhất
def customer_profiles(orders):
    result = {}
    for c in sorted({o["customer"] for o in orders}):
        mine = [o for o in orders if o["customer"] == c]
        freq = {}
        for o in mine:
            freq[o["category"]] = freq.get(o["category"], 0) + 1
        top = max(freq, key=freq.get)
        result[c] = {"orders": len(mine), "total": sum(o["amount"] for o in mine), "top_category": top}
    return result
