# Expected verdict: WA
# Bug: requires paid and in stock and backorder
# Bug (vi): đòi cả ba điều kiện cùng đúng
def approve(orders):
    return [o["paid"] and o["in_stock"] and o["backorder_ok"] for o in orders]
