# Expected verdict: WA
# Bug: two `for` clauses pair every sku with every price: each sku keeps the last price
# Bug (vi): hai mệnh đề `for` ghép mọi sku với mọi giá: mỗi sku giữ giá cuối cùng
def price_map(skus, prices):
    return {s: p for s in skus for p in prices}
