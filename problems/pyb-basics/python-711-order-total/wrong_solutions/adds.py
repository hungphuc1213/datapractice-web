# Expected verdict: WA
# Bug: adds price and quantity instead of multiplying
# Bug (vi): cộng giá với số lượng thay vì nhân
def order_total(price, qty):
    total = price + qty
    return total
