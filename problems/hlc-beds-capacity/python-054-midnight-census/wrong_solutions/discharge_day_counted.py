# Expected verdict: WA
# Bug: Counts patients who left during the day
# Bug (vi): Đếm cả bệnh nhân đã ra viện trong ngày
import numpy as np
import pandas as pd


def solve(stays, wards):
    rows = []
    for w in wards.itertuples():
        s = stays[stays["ward"] == w.ward]
        for d in pd.date_range("2026-06-01", "2026-06-14"):
            census = ((s["admitted_on"] <= d) & (s["discharged_on"].isna() | (s["discharged_on"] >= d))).sum()
            rows.append((w.ward, d, int((s["admitted_on"] == d).sum()), int((s["discharged_on"] == d).sum()), int(census), int(w.beds - census)))
    return pd.DataFrame(rows, columns=["ward", "day", "admissions", "discharges", "census", "free_beds"]).sort_values(["ward", "day"])
