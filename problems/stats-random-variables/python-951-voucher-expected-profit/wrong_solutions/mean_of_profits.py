# Expected verdict: WA
# Bug: Averages the profits of the outcomes without weighting them by their probability
# Bug (vi): Lấy trung bình lợi nhuận các hành vi mà không nhân với xác suất
import numpy as np
import pandas as pd


def solve(outcomes):
    out = outcomes.groupby("campaign", as_index=False)["profit"].mean().rename(columns={"profit": "expected_profit"})
    out["expected_profit"] = out["expected_profit"].round(2)
    return out.sort_values("expected_profit", ascending=False)
