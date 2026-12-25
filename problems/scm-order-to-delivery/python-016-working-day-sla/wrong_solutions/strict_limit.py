# Expected verdict: WA
# Bug: Requires fewer days than the limit
# Bug (vi): Đòi hỏi ít ngày hơn giới hạn
import numpy as np
import pandas as pd


def solve(shipments, holidays, sla):
    d = shipments.merge(sla, on="service")
    a, b = d["pickup_date"].values.astype("datetime64[D]"), d["delivered_date"].values.astype("datetime64[D]")
    d["days"] = np.busday_count(a, b, holidays=holidays["holiday"].values.astype("datetime64[D]"))
    d["ok"] = d["days"] < d["max_days"]
    g = d.groupby("service").agg(shipments=("shipment_id", "count"), avg_working_days=("days", "mean"), on_time=("ok", "sum")).reset_index()
    g["avg_working_days"] = g["avg_working_days"].round(2)
    g["sla_pct"] = (g["on_time"] / g["shipments"] * 100).round(2)
    return g.sort_values("service")
