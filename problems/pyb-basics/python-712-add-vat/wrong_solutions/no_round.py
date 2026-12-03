# Expected verdict: WA
# Bug: forgets to round: returns 37800.54 instead of 37801
# Bug (vi): quên làm tròn: trả về 37800.54 thay vì 37801
def add_vat(amount):
    with_vat = amount * 1.08
    return with_vat
