# Expected verdict: WA
# Bug: gives the bonus only when sales > target (exactly on target gets nothing)
# Bug (vi): chỉ thưởng khi sales > target (đạt đúng mục tiêu không được thưởng)
def tiered_commission(amount):
    first = min(amount, 50_000_000) * 0.03
    second = min(max(amount - 50_000_000, 0), 50_000_000) * 0.05
    third = max(amount - 100_000_000, 0) * 0.07
    return round(first + second + third)


def monthly_payout(reps):
    income = {r["name"]: r["base"] + tiered_commission(r["sales"]) + (2_000_000 if r["sales"] > r["target"] else 0)
              for r in reps}
    return dict(sorted(income.items(), key=lambda kv: (-kv[1], kv[0])))
