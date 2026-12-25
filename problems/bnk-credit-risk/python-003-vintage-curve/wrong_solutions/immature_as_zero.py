# Expected verdict: WA
# Bug: Shows young vintages as if they were already measured
# Bug (vi): Hiển thị vintage còn trẻ như thể đã đo xong
import numpy as np
import pandas as pd


def solve(loans, monthly_dpd):
    m = monthly_dpd.merge(loans, on="loan_id")
    m["mob"] = (m["report_month"].dt.year - m["disbursed_month"].dt.year) * 12 + m["report_month"].dt.month - m["disbursed_month"].dt.month
    last = monthly_dpd["report_month"].max()
    out = loans.groupby("disbursed_month").agg(loans=("loan_id", "count"), amount=("amount", "sum")).reset_index()
    age = (last.year - out["disbursed_month"].dt.year) * 12 + last.month - out["disbursed_month"].dt.month
    for mob in (3, 6):
        bad = m[(m["mob"] <= mob) & (m["dpd"] >= 30)]["loan_id"].unique()
        amt = loans[loans["loan_id"].isin(bad)].groupby("disbursed_month")["amount"].sum()
        rate = (out["disbursed_month"].map(amt).fillna(0) / out["amount"] * 100).round(2)
        out[f"bad_rate_mob{mob}"] = rate
    return out.sort_values("disbursed_month")
