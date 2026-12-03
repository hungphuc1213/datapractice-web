def customer_profiles(orders):
    spend = {}
    counts = {}
    for o in orders:
        c = o["customer"]
        counts[c] = counts.get(c, 0) + 1
        cats = spend.setdefault(c, {})
        cats[o["category"]] = cats.get(o["category"], 0) + o["amount"]
    result = {}
    for c in sorted(spend):
        cats = spend[c]
        top = None
        for cat, value in cats.items():
            if top is None or value > cats[top]:
                top = cat
        result[c] = {"orders": counts[c], "total": sum(cats.values()), "top_category": top}
    return result
