def completed_revenue(orders):
    total = 0
    for o in orders:
        if o["status"].strip().lower() == "completed":
            total += o["qty"] * o["price"]
    return total
