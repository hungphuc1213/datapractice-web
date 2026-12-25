# Expected verdict: WA
# Bug: Shows months that have not happened yet as 0%: young cohorts look terrible
# Bug (vi): Ghi 0% cho tháng chưa diễn ra: cohort mới trông rất tệ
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
        for k in range(0, 6):
            rows.append((c, k, int(size[c]), int(table.loc[c, k]), round(table.loc[c, k] / size[c] * 100, 1)))
    return pd.DataFrame(rows, columns=["cohort", "month_no", "cohort_size", "paying", "retention_pct"])
