# Expected verdict: WA
# Bug: keeps the quantity as text
# Bug (vi): giữ số lượng dạng chữ
def order_lines(orders):
    return [(o["order_id"], *item.split(":")) for o in orders for item in o["items"].split(";")]
