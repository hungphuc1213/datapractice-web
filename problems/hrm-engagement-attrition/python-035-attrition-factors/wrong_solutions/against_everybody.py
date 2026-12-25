# Expected verdict: WA
# Bug: Compares with all employees, who include the group itself
# Bug (vi): So với toàn bộ nhân viên, vốn đã gồm chính nhóm đó
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    factors = {"Compa-ratio below 0.85": e["compa_ratio"] < 0.85, "Manager changed twice or more": e["manager_changes"] >= 2, "No promotion for 3 years": e["years_since_promotion"] >= 3}
    rows = []
    for name, yes in factors.items():
        a, b = e.loc[yes, "left_within_12m"], e["left_within_12m"]
        rows.append((name, len(a), round(a.mean() * 100, 1), round(b.mean() * 100, 1), round(a.mean() / b.mean(), 2)))
    return pd.DataFrame(rows, columns=["factor", "employees", "rate_with_pct", "rate_without_pct", "times_higher"]).sort_values("times_higher", ascending=False)
