# Expected verdict: WA
# Bug: returns the reps in input order
# Bug (vi): trả về theo thứ tự đầu vào
def tiered_commission(amount):
    first = min(amount, 50_000_000) * 0.03
    second = min(max(amount - 50_000_000, 0), 50_000_000) * 0.05
    third = max(amount - 100_000_000, 0) * 0.07
    return round(first + second + third)


def monthly_payout(reps):
    return {r["name"]: r["base"] + tiered_commission(r["sales"]) + (2_000_000 if r["sales"] >= r["target"] else 0)
            for r in reps}
