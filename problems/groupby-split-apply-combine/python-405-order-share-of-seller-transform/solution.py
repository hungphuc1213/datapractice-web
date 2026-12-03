import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"].copy()
    total = d.groupby("seller_id")["gross_amount"].transform("sum")
    d["seller_total"] = total.round(2)
    d["share_pct"] = (d["gross_amount"] / total * 100).round(1)
    return d[["order_id", "seller_id", "gross_amount", "seller_total", "share_pct"]]
