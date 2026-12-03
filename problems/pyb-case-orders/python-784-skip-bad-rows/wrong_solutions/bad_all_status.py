# Expected verdict: WA
# Bug: counts bad prices in cancelled / returned orders too
# Bug (vi): đếm cả giá lỗi trong đơn hủy / trả hàng
def safe_revenue(orders):
    total, bad = 0, 0
    for o in orders:
        try:
            price = int(o["price"])
        except (ValueError, TypeError):
            bad += 1
            continue
        if o["status"].strip().lower() == "completed":
            total += o["qty"] * price
    return (total, bad)
