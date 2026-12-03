# Expected verdict: WA
# Bug: forgets the 150,000 đ cap of BIG10
# Bug (vi): quên mức tối đa 150.000 đ của BIG10
def best_vouchers(orders):
    result = []
    for o in orders:
        code_, best = None, 0
        if o["is_new"] and o["total"] >= 200_000 and 50_000 > best:
            code_, best = "NEW50", 50_000
        if o["total"] >= 1_000_000 and round(o["total"] * 0.1) > best:
            code_, best = "BIG10", round(o["total"] * 0.1)
        if o["items"] >= 5 and 30_000 > best:
            code_, best = "MULTI", 30_000
        result.append((code_, best))
    return result
