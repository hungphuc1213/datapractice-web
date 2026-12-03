# Expected verdict: WA
# Bug: keeps only the first item of each order
# Bug (vi): chỉ giữ món đầu tiên của mỗi đơn
def order_lines(orders):
    out = []
    for o in orders:
        sku, qty = o["items"].split(";")[0].split(":")
        out.append((o["order_id"], sku, int(qty)))
    return out
