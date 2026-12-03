# Expected verdict: WA
# Bug: puts the weight check in the same if/elif chain: heavy inner parcels lose their base fee
# Bug (vi): đặt điều kiện cân nặng chung chuỗi if/elif: kiện nặng mất phí cơ bản
def zone_fees(orders):
    fees = []
    for o in orders:
        if o["weight"] > 3:
            fee = 10000
        elif o["zone"] == "inner":
            fee = 15000
        elif o["zone"] == "outer":
            fee = 25000
        else:
            fee = 40000
        fees.append(fee)
    return fees
