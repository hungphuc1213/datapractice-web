# Expected verdict: WA
# Bug: Looks only at the status in month k and forgets loans that were late earlier
# Bug (vi): Chỉ nhìn trạng thái đúng tháng k, quên khoản vay từng trễ trước đó
import numpy as np
import pandas as pd


def solve(loans, monthly_dpd):
    m = monthly_dpd.merge(loans, on="loan_id")
    m["mob"] = (m["report_month"].dt.year - m["disbursed_month"].dt.year) * 12 + m["report_month"].dt.month - m["disbursed_month"].dt.month
    last = monthly_dpd["report_month"].max()
    out = loans.groupby("disbursed_month").agg(loans=("loan_id", "count"), amount=("amount", "sum")).reset_index()
    age = (last.year - out["disbursed_month"].dt.year) * 12 + last.month - out["disbursed_month"].dt.month
    for mob in (3, 6):
        bad = m[(m["mob"] == mob) & (m["dpd"] >= 30)]["loan_id"].unique()
        amt = loans[loans["loan_id"].isin(bad)].groupby("disbursed_month")["amount"].sum()
        rate = (out["disbursed_month"].map(amt).fillna(0) / out["amount"] * 100).round(2)
        out[f"bad_rate_mob{mob}"] = rate.where(age >= mob)
    return out.sort_values("disbursed_month")
