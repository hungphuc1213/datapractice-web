import numpy as np
import pandas as pd


def solve(shipments):
    s = shipments.dropna(subset=["delivered_date"]).copy()
    s["lead"] = (s["delivered_date"] - s["order_date"]).dt.days
    s["warehouse"] = (s["handover_date"] - s["order_date"]).dt.days
    g = s.groupby("region")
    out = pd.DataFrame({
        "delivered_orders": g.size(),
        "p50_days": g["lead"].quantile(0.5).round(1),
        "p90_days": g["lead"].quantile(0.9).round(1),
        "warehouse_share_pct": (g["warehouse"].sum() / g["lead"].sum() * 100).round(2),
    }).reset_index()
    return out.sort_values(["p90_days", "region"], ascending=[False, True])
