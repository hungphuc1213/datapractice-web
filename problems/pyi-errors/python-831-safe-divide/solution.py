def success_rates(pairs):
    rates = []
    for p in pairs:
        try:
            rates.append(round(p["success"] / p["total"], 4))
        except ZeroDivisionError:
            rates.append(None)
    return rates
