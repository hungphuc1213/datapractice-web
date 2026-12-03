# Expected verdict: WA
# Bug: Compares with the overall average -> Electronics orders always win
# Bug (vi): So với trung bình chung -> đơn Electronics luôn vượt
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    avg = d["gross_amount"].mean()
    d["category_avg"] = round(avg, 2)
    out = d[d["gross_amount"] > avg]
    return out.sort_values(["category", "gross_amount", "order_id"], ascending=[True, False, True])[["order_id", "category", "gross_amount", "category_avg"]]
