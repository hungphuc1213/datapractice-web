# Expected verdict: WA
# Bug: Uses < 2026-02-14 -> the last day is lost
# Bug (vi): Dùng < 2026-02-14 -> mất ngày cuối
import numpy as np
import pandas as pd


def solve(orders):
    m = (orders["order_date"] >= "2026-02-01") & (orders["order_date"] < "2026-02-14") & (orders["quantity"] >= 2) & orders["payment_method"].isin(["card", "mobile"])
    return orders.loc[m, ["order_id", "order_date", "store_id", "quantity", "payment_method"]].sort_values(["order_date", "order_id"])
