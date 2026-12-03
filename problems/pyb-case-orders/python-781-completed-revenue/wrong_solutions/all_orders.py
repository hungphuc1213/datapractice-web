# Expected verdict: WA
# Bug: counts cancelled and returned orders too
# Bug (vi): tính cả đơn đã hủy và trả hàng
def completed_revenue(orders):
    return sum(o["qty"] * o["price"] for o in orders)
