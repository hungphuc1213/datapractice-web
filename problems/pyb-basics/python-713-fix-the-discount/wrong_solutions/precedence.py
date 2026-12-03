# Expected verdict: WA
# Bug: operator precedence: price * 1 - pct / 100 subtracts a tiny number instead of a percentage
# Bug (vi): thứ tự ưu tiên phép toán: price * 1 - pct / 100 chỉ trừ đi một số rất nhỏ thay vì phần trăm
def price_after_discount(price, pct):
    return round(price * 1 - pct / 100)
