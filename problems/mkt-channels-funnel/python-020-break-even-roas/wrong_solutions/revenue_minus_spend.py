# Expected verdict: WA
# Bug: Subtracts the spend from the revenue and forgets the cost of the products
# Bug (vi): Lấy doanh thu trừ chi phí quảng cáo, quên giá vốn
import numpy as np
import pandas as pd


def solve(campaigns):
    d = campaigns.copy()
    d["roas"] = (d["revenue"] / d["spend"]).round(2)
    d["break_even_roas"] = (100 / d["margin_pct"]).round(2)
    d["profit"] = (d["revenue"] - d["spend"]).round(0)
    d["decision"] = np.where(d["profit"] > 0, "Scale", "Fix or stop")
    return d.sort_values("profit", ascending=False)[["campaign", "roas", "break_even_roas", "profit", "decision"]]
