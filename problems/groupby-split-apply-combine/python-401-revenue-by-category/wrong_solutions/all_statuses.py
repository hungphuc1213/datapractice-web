# Expected verdict: WA
# Bug: Does not filter delivered orders -> cancelled and returned orders count as revenue
# Bug (vi): Không lọc đơn đã giao -> đơn hủy và hoàn được tính vào doanh thu
import numpy as np
import pandas as pd


def solve(orders):
    out = orders.groupby("category", as_index=False)["gross_amount"].sum().rename(columns={"gross_amount": "revenue"})
    out["revenue"] = out["revenue"].round(2)
    return out.sort_values("revenue", ascending=False)
