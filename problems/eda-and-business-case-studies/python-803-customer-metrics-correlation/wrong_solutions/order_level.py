# Expected verdict: WA
# Bug: Correlates at order level instead of customer level
# Bug (vi): Tính tương quan ở cấp đơn thay vì cấp khách hàng
import numpy as np
import pandas as pd


def solve(orders):
    o = orders.assign(orders=1, avg_amount=orders["amount_usd"], total_spend=orders["amount_usd"])
    m = o[["orders", "avg_amount", "total_spend"]].corr().round(3)
    return m.rename_axis("metric").reset_index()
