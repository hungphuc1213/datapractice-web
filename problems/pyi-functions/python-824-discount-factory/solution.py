def make_discount(pct):
    def apply(price):
        return round(price * (1 - pct / 100))
    return apply
