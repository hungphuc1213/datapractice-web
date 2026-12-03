def ticket_price(base, *, member=False, student=False):
    discount = 0.2 if student else 0.1 if member else 0
    return round(base * (1 - discount))
