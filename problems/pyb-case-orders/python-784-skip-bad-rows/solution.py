def safe_revenue(orders):
    total, bad = 0, 0
    for o in orders:
        if not o["status"].strip().lower() == "completed":
            continue
        try:
            price = int(o["price"])
        except (ValueError, TypeError):
            bad += 1
            continue
        total += o["qty"] * price
    return (total, bad)
