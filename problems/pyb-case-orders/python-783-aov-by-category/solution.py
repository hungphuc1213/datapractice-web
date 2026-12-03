def aov_by_category(orders):
    value, count = {}, {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            c = o["category"]
            value[c] = value.get(c, 0) + o["qty"] * o["price"]
            count[c] = count.get(c, 0) + 1
    aov = {c: round(value[c] / count[c]) for c in value}
    return dict(sorted(aov.items(), key=lambda kv: -kv[1]))
