# Expected verdict: WA
# Bug: Uses > 5 -> sellers with exactly 5 orders are dropped
# Bug (vi): Dùng > 5 -> người bán có đúng 5 đơn bị loại
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"]
    kept = d.groupby("seller_id").filter(lambda g: len(g) > 5)
    return kept[["order_id", "seller_id", "gross_amount"]]
