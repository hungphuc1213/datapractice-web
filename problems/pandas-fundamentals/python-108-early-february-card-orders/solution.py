import numpy as np
import pandas as pd


def solve(orders):
    m = (orders["order_date"].between("2026-02-01", "2026-02-14")
         & (orders["quantity"] >= 2)
         & orders["payment_method"].isin(["card", "mobile"]))
    out = orders.loc[m, ["order_id", "order_date", "store_id", "quantity", "payment_method"]]
    return out.sort_values(["order_date", "order_id"])
