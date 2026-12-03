# Expected verdict: WA
# Bug: shows the unit price instead of qty × price
# Bug (vi): hiện đơn giá thay vì qty × price
def invoice_lines(items):
    lines = [f"{it['name'].title()} x{it['qty']}: {it['price']:,} đ" for it in items]
    total = sum(it["qty"] * it["price"] for it in items)
    return lines + [f"TOTAL: {total:,} đ"]
