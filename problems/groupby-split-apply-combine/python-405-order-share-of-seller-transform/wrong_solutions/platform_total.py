# Expected verdict: WA
# Bug: Uses the platform total instead of the seller's total
# Bug (vi): Dùng tổng của cả sàn thay vì tổng của người bán
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    total = d["gross_amount"].sum()
    d["seller_total"] = round(total, 2)
    d["share_pct"] = (d["gross_amount"] / total * 100).round(1)
    return d[["order_id", "seller_id", "gross_amount", "seller_total", "share_pct"]]
