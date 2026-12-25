# Expected verdict: WA
# Bug: Divides by the salary of women
# Bug (vi): Chia cho lương của nữ
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    avg = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="mean")
    n = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="size", fill_value=0)
    both = (n["F"] > 0) & (n["M"] > 0)
    gap = ((avg["M"] - avg["F"]) / avg["F"] * 100)[both]
    w = n["F"][both]
    men, women = e.loc[e["gender"] == "M", "salary"].mean(), e.loc[e["gender"] == "F", "salary"].mean()
    raw = (men - women) / women * 100
    adj = (gap * w).sum() / w.sum()
    return pd.DataFrame({"metric": ["Unadjusted gap", "Adjusted gap", "Explained by level"], "value_pct": [round(raw, 2), round(adj, 2), round(raw - adj, 2)]})
