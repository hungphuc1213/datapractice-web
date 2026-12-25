# Expected verdict: WA
# Bug: Books the whole invoice in the first month
# Bug (vi): Ghi toàn bộ hóa đơn vào tháng đầu tiên
import numpy as np
import pandas as pd


def solve(invoices):
    d = invoices.copy()
    months = pd.date_range("2026-01-01", "2026-06-01", freq="MS")
    d["per_month"] = d["amount"] / d["months_covered"]
    rows = []
    for m in months:
        age = (m.year - d["period_start"].dt.year) * 12 + m.month - d["period_start"].dt.month
        running = (age >= 0) & (age < d["months_covered"])
        left = (d["months_covered"] - age - 1).clip(lower=0).where(age >= 0, 0)
        rows.append((m, d.loc[age == 0, "amount"].sum(), d.loc[age == 0, "amount"].sum(), (d["per_month"] * left).sum()))
    out = pd.DataFrame(rows, columns=["month", "billed", "revenue", "deferred_end"])
    return out.round({"billed": 0, "revenue": 0, "deferred_end": 0})
