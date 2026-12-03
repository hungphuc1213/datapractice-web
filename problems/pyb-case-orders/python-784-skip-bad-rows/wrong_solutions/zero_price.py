# Expected verdict: WA
# Bug: uses price 0 for bad rows but does not count them
# Bug (vi): dùng giá 0 cho dòng lỗi nhưng không đếm chúng
def safe_revenue(orders):
    total = 0
    for o in orders:
        if o["status"].strip().lower() == "completed":
            try:
                total += o["qty"] * int(o["price"])
            except (ValueError, TypeError):
                pass
    return (total, 0)
