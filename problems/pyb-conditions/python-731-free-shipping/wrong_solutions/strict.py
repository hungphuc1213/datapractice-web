# Expected verdict: WA
# Bug: uses > instead of >=: a 300,000 đ order is charged
# Bug (vi): dùng > thay vì >=: đơn 300.000 đ vẫn bị tính phí
def shipping_fees(order_values):
    return [0 if v > 300000 else 30000 for v in order_values]
