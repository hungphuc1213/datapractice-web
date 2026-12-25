# Expected verdict: WA
# Bug: Accumulates across channels, so later channels start with other channels' money
# Bug (vi): Cộng dồn xuyên qua các kênh nên kênh sau được hưởng tiền của kênh trước
import numpy as np
import pandas as pd


def solve(channels, monthly_margin):
    m = monthly_margin.sort_values(["channel", "month_no"])
    m = m.merge(channels, on="channel")
    m["cum"] = m["contribution"].cumsum()
    paid = m[m["cum"] >= m["marketing_cost"]].groupby("channel")["month_no"].min()
    total = m.groupby("channel")["contribution"].sum()
    out = channels.copy()
    out["cac"] = (out["marketing_cost"] / out["new_customers"]).round(0)
    out["ltv_6m"] = (out["channel"].map(total) / out["new_customers"]).round(0)
    out["ltv_to_cac"] = (out["channel"].map(total) / out["marketing_cost"]).round(2)
    out["payback_month"] = out["channel"].map(paid)
    return out[["channel", "cac", "ltv_6m", "ltv_to_cac", "payback_month"]].sort_values("channel")
