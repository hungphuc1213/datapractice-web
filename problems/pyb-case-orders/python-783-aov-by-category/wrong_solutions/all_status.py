# Expected verdict: WA
# Bug: includes cancelled and returned orders
# Bug (vi): tính cả đơn hủy và trả hàng
def aov_by_category(orders):
    value, count = {}, {}
    for o in orders:
        value[o["category"]] = value.get(o["category"], 0) + o["qty"] * o["price"]
        count[o["category"]] = count.get(o["category"], 0) + 1
    aov = {c: round(value[c] / count[c]) for c in value}
    return dict(sorted(aov.items(), key=lambda kv: -kv[1]))
