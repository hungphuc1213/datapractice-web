# Expected verdict: WA
# Bug: skips unknown codes instead of using 0
# Bug (vi): bỏ qua mã không có thay vì dùng 0
def lookup_prices(price_list, skus):
    return [price_list[s] for s in skus if s in price_list]
