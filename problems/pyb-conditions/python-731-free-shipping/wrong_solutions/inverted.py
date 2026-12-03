# Expected verdict: WA
# Bug: the condition is reversed: big orders pay, small ones are free
# Bug (vi): điều kiện bị đảo: đơn lớn trả phí, đơn nhỏ miễn phí
def shipping_fees(order_values):
    return [30000 if v >= 300000 else 0 for v in order_values]
