# Expected verdict: WA
# Bug: Sorts ascending instead of high to low
# Bug (vi): Sắp tăng dần thay vì từ cao xuống thấp
import numpy as np
import pandas as pd


def solve(orders):
    delivered = orders[orders["status"] == "delivered"]
    out = delivered.groupby("category", as_index=False)["gross_amount"].sum().rename(columns={"gross_amount": "revenue"})
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue")
