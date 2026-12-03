def invoice_lines(items):
    lines = []
    total = 0
    for it in items:
        amount = it["qty"] * it["price"]
        total += amount
        lines.append(f"{it['name'].title()} x{it['qty']}: {amount:,} đ")
    lines.append(f"TOTAL: {total:,} đ")
    return lines
