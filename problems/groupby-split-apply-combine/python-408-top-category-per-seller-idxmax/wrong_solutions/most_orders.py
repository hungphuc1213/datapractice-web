# Expected verdict: WA
# Bug: Picks the category with the most orders instead of the most revenue
# Bug (vi): Chọn ngành có nhiều đơn nhất thay vì doanh thu cao nhất
import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders[orders["status"] == "delivered"]
    cnt = d.groupby(["seller_id", "category"], as_index=False).agg(n=("order_id", "count"), revenue=("gross_amount", "sum")).sort_values(["seller_id", "category"])
    best = cnt.loc[cnt.groupby("seller_id")["n"].idxmax()].rename(columns={"category": "top_category"})
    best["revenue"] = best["revenue"].round(2)
    best["seller_name"] = best["seller_id"].map(sellers.set_index("seller_id")["seller_name"])
    return best[["seller_id", "seller_name", "top_category", "revenue"]].sort_values("seller_id")
