# Expected verdict: WA
# Bug: Starts with the largest margin per case and uses up the theatre
# Bug (vi): Bắt đầu từ loại lãi nhiều nhất mỗi ca và dùng hết phòng mổ
import numpy as np
import pandas as pd


def solve(procedures, theatre):
    d = procedures.copy()
    d["margin"] = d["payment"] - d["variable_cost"]
    d["per_hour"] = d["margin"] / (d["theatre_min"] / 60)
    d = d.sort_values(["margin", "procedure"], ascending=[False, True]).reset_index(drop=True)
    left = int(theatre["hours_available"].iloc[0]) * 60
    cases = []
    for row in d.itertuples():
        k = min(row.waiting_patients, left // row.theatre_min)
        left -= k * row.theatre_min
        cases.append(k)
    d["cases"] = cases
    d["total_margin"] = d["cases"] * d["margin"]
    d["margin_per_hour"] = d["per_hour"].round(0)
    return d[["procedure", "margin", "margin_per_hour", "cases", "total_margin"]]
