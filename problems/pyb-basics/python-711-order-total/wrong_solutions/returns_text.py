# Expected verdict: WA
# Bug: returns the total as text (str(total)): '155000' is not 155000
# Bug (vi): trả về tổng dưới dạng chuỗi (str(total)): '155000' khác 155000
def order_total(price, qty):
    total = price * qty
    return str(total)
