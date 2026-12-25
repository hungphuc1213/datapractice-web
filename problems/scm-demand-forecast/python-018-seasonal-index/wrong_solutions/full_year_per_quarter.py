# Expected verdict: WA
# Bug: Multiplies the index by the whole year
# Bug (vi): Nhân chỉ số với kế hoạch cả năm
import numpy as np
import pandas as pd


def solve(sales, plan_2026):
    d = sales.copy()
    d["ratio"] = d["units"] / d.groupby(["product", "year"])["units"].transform("mean")
    idx = d.groupby(["product", "quarter"])["ratio"].mean().reset_index(name="index")
    out = idx.merge(plan_2026, on="product")
    out["plan_units"] = (out["annual_units"] / 1 * out["index"]).round(0)
    out["seasonal_index"] = out["index"].round(3)
    return out[["product", "quarter", "seasonal_index", "plan_units"]].sort_values(["product", "quarter"])
