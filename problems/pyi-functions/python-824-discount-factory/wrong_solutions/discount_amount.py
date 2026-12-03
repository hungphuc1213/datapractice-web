# Expected verdict: WA
# Bug: the returned function gives the discount amount instead of the new price
# Bug (vi): hàm được trả về cho ra số tiền giảm thay vì giá mới
def make_discount(pct):
    def apply(price):
        return round(price * pct / 100)
    return apply
