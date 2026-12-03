# Expected verdict: WA
# Bug: applies one rate to the whole amount (7% on everything above 100M)
# Bug (vi): áp một mức cho toàn bộ doanh số (7% cho tất cả nếu trên 100 triệu)
def tiered_commissions(sales):
    out = []
    for s in sales:
        rate = 0.07 if s > 100_000_000 else 0.05 if s > 50_000_000 else 0.03
        out.append(round(s * rate))
    return out
