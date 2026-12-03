# Expected verdict: WA
# Bug: Takes max of category and max of revenue separately -> the category does not belong to the revenue
# Bug (vi): Lấy max của ngành và max của doanh thu riêng rẽ -> ngành không khớp với doanh thu
import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders[orders["status"] == "delivered"]
    rev = d.groupby(["seller_id", "category"], as_index=False)["gross_amount"].sum()
    best = rev.groupby("seller_id", as_index=False).agg(top_category=("category", "max"), revenue=("gross_amount", "max"))
    best["revenue"] = best["revenue"].round(2)
    best["seller_name"] = best["seller_id"].map(sellers.set_index("seller_id")["seller_name"])
    return best[["seller_id", "seller_name", "top_category", "revenue"]].sort_values("seller_id")
