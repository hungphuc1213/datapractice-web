# Expected verdict: WA
# Bug: Gives every level the same weight, also one with very few women
# Bug (vi): Cho mọi cấp trọng số như nhau, kể cả cấp rất ít nữ
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    avg = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="mean")
    n = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="size", fill_value=0)
    both = (n["F"] > 0) & (n["M"] > 0)
    gap = ((avg["M"] - avg["F"]) / avg["M"] * 100)[both]
    w = n["F"][both]
    men, women = e.loc[e["gender"] == "M", "salary"].mean(), e.loc[e["gender"] == "F", "salary"].mean()
    raw = (men - women) / men * 100
    adj = gap.mean()
    return pd.DataFrame({"metric": ["Unadjusted gap", "Adjusted gap", "Explained by level"], "value_pct": [round(raw, 2), round(adj, 2), round(raw - adj, 2)]})
