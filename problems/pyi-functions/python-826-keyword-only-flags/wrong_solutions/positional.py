# Expected verdict: WA
# Bug: flags are normal parameters: positional calls still work
# Bug (vi): cờ là tham số thường: vẫn gọi theo vị trí được
def ticket_price(base, member=False, student=False):
    discount = 0.2 if student else 0.1 if member else 0
    return round(base * (1 - discount))
