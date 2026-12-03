def tiered_commission(amount):
    first = min(amount, 50_000_000) * 0.03
    second = min(max(amount - 50_000_000, 0), 50_000_000) * 0.05
    third = max(amount - 100_000_000, 0) * 0.07
    return round(first + second + third)


def kpi_bonus(sales, target):
    return 2_000_000 if sales >= target else 0


def monthly_payout(reps):
    income = {}
    for r in reps:
        income[r["name"]] = r["base"] + tiered_commission(r["sales"]) + kpi_bonus(r["sales"], r["target"])
    ordered = sorted(income.items(), key=lambda kv: (-kv[1], kv[0]))
    return dict(ordered)
