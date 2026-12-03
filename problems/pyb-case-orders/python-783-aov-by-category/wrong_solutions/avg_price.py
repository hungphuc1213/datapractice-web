# Expected verdict: WA
# Bug: averages the unit price, ignoring the quantity
# Bug (vi): lấy trung bình đơn giá, bỏ qua số lượng
def aov_by_category(orders):
    value, count = {}, {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            value[o["category"]] = value.get(o["category"], 0) + o["price"]
            count[o["category"]] = count.get(o["category"], 0) + 1
    aov = {c: round(value[c] / count[c]) for c in value}
    return dict(sorted(aov.items(), key=lambda kv: -kv[1]))
