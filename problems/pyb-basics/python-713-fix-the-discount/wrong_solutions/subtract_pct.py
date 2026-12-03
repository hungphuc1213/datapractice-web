# Expected verdict: WA
# Bug: subtracts the percentage as đồng (price - pct)
# Bug (vi): trừ thẳng số phần trăm như tiền (price - pct)
def price_after_discount(price, pct):
    return round(price - pct)
