# Expected verdict: WA
# Bug: forgets the TOTAL line
# Bug (vi): quên dòng TOTAL
def invoice_lines(items):
    return [f"{it['name'].title()} x{it['qty']}: {it['qty'] * it['price']:,} đ" for it in items]
