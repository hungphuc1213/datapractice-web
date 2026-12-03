# Expected verdict: WA
# Bug: Forgets the payment filter -> cash orders appear
# Bug (vi): Quên lọc thanh toán -> đơn tiền mặt xuất hiện
import numpy as np
import pandas as pd


def solve(orders):
    m = orders["order_date"].between("2026-02-01", "2026-02-14") & (orders["quantity"] >= 2)
    return orders.loc[m, ["order_id", "order_date", "store_id", "quantity", "payment_method"]].sort_values(["order_date", "order_id"])
