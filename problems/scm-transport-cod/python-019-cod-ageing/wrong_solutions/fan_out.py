# Expected verdict: WA
# Bug: Merges the transfers row by row: a parcel paid in two parts is counted twice
# Bug (vi): Merge từng lần chuyển: kiện trả làm hai lần bị tính hai lần
import numpy as np
import pandas as pd


def solve(parcels, transfers):
    paid = transfers
    d = parcels.merge(paid, on="parcel_id", how="left")
    d["open"] = d["cod_amount"] - d["amount"].fillna(0)
    late = (pd.Timestamp("2026-06-30") - d["delivered_date"]).dt.days - 7
    d["not_due"] = d["open"].where(late <= 0, 0)
    d["overdue_1_7"] = d["open"].where((late > 0) & (late <= 7), 0)
    d["overdue_8_plus"] = d["open"].where(late > 7, 0)
    g = d.groupby("carrier")[["open", "not_due", "overdue_1_7", "overdue_8_plus"]].sum().astype("int64")
    g["overdue_pct"] = ((g["overdue_1_7"] + g["overdue_8_plus"]) / g["open"] * 100).round(2)
    return g.rename(columns={"open": "open_amount"}).reset_index().sort_values("carrier")
