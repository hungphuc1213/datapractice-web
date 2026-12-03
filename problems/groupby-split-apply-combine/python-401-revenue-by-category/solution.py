import numpy as np
import pandas as pd


def solve(orders):
    delivered = orders[orders["status"] == "delivered"]
    out = delivered.groupby("category", as_index=False)["gross_amount"].sum()
    out = out.rename(columns={"gross_amount": "revenue"})
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue", ascending=False)
