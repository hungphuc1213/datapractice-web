# Expected verdict: WA
# Bug: uses if/elif: takes the first voucher that applies, not the best one
# Bug (vi): dùng if/elif: lấy voucher đầu tiên áp dụng được, không phải voucher tốt nhất
def best_vouchers(orders):
    result = []
    for o in orders:
        if o["is_new"] and o["total"] >= 200_000:
            result.append(("NEW50", 50_000))
        elif o["total"] >= 1_000_000:
            result.append(("BIG10", min(round(o["total"] * 0.1), 150_000)))
        elif o["items"] >= 5:
            result.append(("MULTI", 30_000))
        else:
            result.append((None, 0))
    return result
