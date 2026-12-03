# Expected verdict: WA
# Bug: returns only the VAT (amount × 0.08), not the bill with VAT
# Bug (vi): chỉ trả về tiền thuế (amount × 0.08), không phải hóa đơn sau VAT
def add_vat(amount):
    return round(amount * 0.08)
