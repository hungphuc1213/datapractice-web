# Expected verdict: WA
# Bug: Divides by the month before instead of the starting size
# Bug (vi): Chia cho tháng liền trước thay vì quy mô ban đầu
import numpy as np
import pandas as pd


def solve(payments):
    d = payments.copy()
    first = d.groupby("account")["month"].transform("min")
    d["month_no"] = (d["month"].dt.year - first.dt.year) * 12 + d["month"].dt.month - first.dt.month
    d["cohort"] = first
    table = d.pivot_table(index="cohort", columns="month_no", values="account", aggfunc="nunique").reindex(columns=range(0, 6)).fillna(0)
    size = table[0]
    last = pd.Timestamp("2026-06-01")
    rows = []
    for c in table.index:
        for k in range(0, (last.year - c.year) * 12 + last.month - c.month + 1):
            rows.append((c, k, int(size[c]), int(table.loc[c, k]), round(table.loc[c, k] / (table.loc[c, k - 1] if k else size[c]) * 100, 1)))
    return pd.DataFrame(rows, columns=["cohort", "month_no", "cohort_size", "paying", "retention_pct"])
