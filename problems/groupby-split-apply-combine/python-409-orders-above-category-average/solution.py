import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    avg = d.groupby("category")["gross_amount"].transform("mean")
    d["category_avg"] = avg.round(2)
    out = d[d["gross_amount"] > avg]
    return out.sort_values(["category", "gross_amount", "order_id"], ascending=[True, False, True])[["order_id", "category", "gross_amount", "category_avg"]]
