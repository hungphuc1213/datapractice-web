def bonuses(sales, rate=0.02):
    return [round(s * rate) for s in sales]
