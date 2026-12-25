# Expected verdict: WA
# Bug: Treats any repeated purchase as a double charge
# Bug (vi): Coi mọi lần mua lặp lại là trừ đôi
import numpy as np
import pandas as pd


def solve(payments):
    p = payments[payments["status"] == "success"].sort_values(["card_id", "merchant", "amount", "minute", "payment_id"])
    gap = p.groupby(["card_id", "merchant", "amount"])["minute"].diff()
    d = p[gap < 1e9 + 0 * 5]
    g = d.groupby("merchant").agg(double_charges=("payment_id", "count"), amount_to_refund=("amount", "sum"))
    n = payments[payments["status"] == "success"].groupby("merchant")["payment_id"].count().rename("successful_payments")
    out = n.to_frame().join(g).fillna(0).astype("int64").reset_index()
    out["double_rate_pct"] = (out["double_charges"] / out["successful_payments"] * 100).round(2)
    return out.sort_values("merchant")
