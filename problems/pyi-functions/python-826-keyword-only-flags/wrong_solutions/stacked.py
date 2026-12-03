# Expected verdict: WA
# Bug: adds both discounts (30%)
# Bug (vi): cộng dồn hai mức giảm (30%)
def ticket_price(base, *, member=False, student=False):
    return round(base * (1 - 0.1 * member - 0.2 * student))
