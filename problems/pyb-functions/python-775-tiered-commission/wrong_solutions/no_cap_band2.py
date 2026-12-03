# Expected verdict: WA
# Bug: the 5% band is not capped at 50,000,000 đ
# Bug (vi): bậc 5% không bị giới hạn ở 50.000.000 đ
def tiered_commissions(sales):
    out = []
    for s in sales:
        c = min(s, 50_000_000) * 0.03 + max(s - 50_000_000, 0) * 0.05 + max(s - 100_000_000, 0) * 0.07
        out.append(round(c))
    return out
