# Expected verdict: WA
# Bug: returns only the VAT amount (p * 0.1)
# Bug (vi): chỉ trả về tiền thuế (p * 0.1)
def with_vat(prices):
    return [round(p * 0.1) for p in prices]
