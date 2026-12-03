import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders[orders["status"] == "delivered"]
    rev = d.groupby(["seller_id", "category"], as_index=False)["gross_amount"].sum()
    rev = rev.sort_values(["seller_id", "category"])
    best = rev.loc[rev.groupby("seller_id")["gross_amount"].idxmax()]
    best = best.rename(columns={"category": "top_category", "gross_amount": "revenue"})
    best["revenue"] = best["revenue"].round(2)
    best["seller_name"] = best["seller_id"].map(sellers.set_index("seller_id")["seller_name"])
    return best[["seller_id", "seller_name", "top_category", "revenue"]].sort_values("seller_id")
