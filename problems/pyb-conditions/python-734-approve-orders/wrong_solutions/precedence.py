# Expected verdict: WA
# Bug: no parentheses: an unpaid order with backorder_ok is approved
# Bug (vi): thiếu ngoặc: đơn chưa thanh toán nhưng chấp nhận chờ hàng vẫn được duyệt
def approve(orders):
    return [o["paid"] and o["in_stock"] or o["backorder_ok"] for o in orders]
