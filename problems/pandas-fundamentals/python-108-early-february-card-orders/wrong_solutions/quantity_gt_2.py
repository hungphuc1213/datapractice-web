# Expected verdict: WA
# Bug: quantity > 2 -> 2-cup orders are dropped
# Bug (vi): quantity > 2 -> mất đơn 2 ly
import numpy as np
import pandas as pd


def solve(orders):
    m = orders["order_date"].between("2026-02-01", "2026-02-14") & (orders["quantity"] > 2) & orders["payment_method"].isin(["card", "mobile"])
    return orders.loc[m, ["order_id", "order_date", "store_id", "quantity", "payment_method"]].sort_values(["order_date", "order_id"])
