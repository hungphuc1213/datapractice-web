# Expected verdict: WA
# Bug: forgets the heavy-parcel surcharge
# Bug (vi): quên phụ phí kiện nặng
def zone_fees(orders):
    base = {"inner": 15000, "outer": 25000, "remote": 40000}
    return [base[o["zone"]] for o in orders]
