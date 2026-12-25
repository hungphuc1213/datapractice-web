# Expected verdict: WA
# Bug: Divides both curves by all loans
# Bug (vi): Chia cả hai đường cho tổng số khoản vay
import numpy as np
import pandas as pd


def solve(loans):
    d = loans.copy()
    d["band"] = d["score"] // 50 * 50
    g = d.groupby("band").agg(loans=("loan_id", "count"), bad=("is_bad", "sum")).reset_index().sort_values("band")
    g["good"] = g["loans"] - g["bad"]
    g["cum_bad_pct"] = g["bad"].cumsum() / g["loans"].sum() * 100
    g["cum_good_pct"] = g["good"].cumsum() / g["loans"].sum() * 100
    g["gap"] = (g["cum_bad_pct"] - g["cum_good_pct"]).round(2)
    g["is_ks"] = np.where(g["gap"] == g["gap"].max(), "yes", "no")
    g[["cum_bad_pct", "cum_good_pct"]] = g[["cum_bad_pct", "cum_good_pct"]].round(2)
    return g[["band", "loans", "bad", "cum_bad_pct", "cum_good_pct", "gap", "is_ks"]]
