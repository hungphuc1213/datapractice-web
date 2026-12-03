def zone_fees(orders):
    fees = []
    for o in orders:
        if o["zone"] == "inner":
            fee = 15000
        elif o["zone"] == "outer":
            fee = 25000
        else:
            fee = 40000
        if o["weight"] > 3:
            fee += 10000
        fees.append(fee)
    return fees
