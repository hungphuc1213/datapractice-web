# Expected verdict: WA
# Bug: Looks only at people who are still employed today
# Bug (vi): Chỉ xét những người hiện còn làm việc
import numpy as np
import pandas as pd


def solve(employees):
    e = employees[employees["leave_date"].isna()]
    rows = []
    for start in pd.date_range("2026-01-01", "2026-06-01", freq="MS"):
        end = start + pd.offsets.MonthEnd(1)
        before = start - pd.Timedelta(days=1)
        def present(d):
            return int(((e["hire_date"] <= d) & (e["leave_date"].isna() | (e["leave_date"] > d))).sum())
        joined = int(((e["hire_date"] >= start) & (e["hire_date"] <= end)).sum())
        rows.append((start.strftime("%Y-%m"), present(before), joined, present(before) + joined - present(end), present(end)))
    return pd.DataFrame(rows, columns=["month", "opening", "joined", "left", "closing"])
