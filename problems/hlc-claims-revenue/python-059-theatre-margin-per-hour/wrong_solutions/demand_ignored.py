# Expected verdict: WA
# Bug: Plans more operations than there are patients
# Bug (vi): Xếp nhiều ca hơn số bệnh nhân đang chờ
import numpy as np
import pandas as pd


def solve(procedures, theatre):
    d = procedures.copy()
    d["margin"] = d["payment"] - d["variable_cost"]
    d["per_hour"] = d["margin"] / (d["theatre_min"] / 60)
    d = d.sort_values(["per_hour", "procedure"], ascending=[False, True]).reset_index(drop=True)
    left = int(theatre["hours_available"].iloc[0]) * 60
    cases = []
    for row in d.itertuples():
        k = left // row.theatre_min
        left -= k * row.theatre_min
        cases.append(k)
    d["cases"] = cases
    d["total_margin"] = d["cases"] * d["margin"]
    d["margin_per_hour"] = d["per_hour"].round(0)
    return d[["procedure", "margin", "margin_per_hour", "cases", "total_margin"]]
