# Expected verdict: WA
# Bug: Computes the seller total before filtering -> cancelled and returned orders inflate it
# Bug (vi): Tính tổng trước khi lọc -> đơn hủy và hoàn làm phình tổng
import numpy as np
import pandas as pd


def solve(orders):
    total = orders.groupby("seller_id")["gross_amount"].transform("sum")
    d = orders.assign(seller_total=total.round(2), share_pct=(orders["gross_amount"] / total * 100).round(1))
    d = d[d["status"] == "delivered"]
    return d[["order_id", "seller_id", "gross_amount", "seller_total", "share_pct"]]
