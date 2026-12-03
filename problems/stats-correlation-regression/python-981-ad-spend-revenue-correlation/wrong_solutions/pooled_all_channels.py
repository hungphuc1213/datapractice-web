# Expected verdict: WA
# Bug: Computes one correlation on all channels together and repeats it for every channel
# Bug (vi): Tính một hệ số tương quan trên mọi kênh gộp lại rồi lặp lại cho từng kênh
import numpy as np
import pandas as pd


def solve(weekly_marketing):
    r = weekly_marketing["ad_spend"].corr(weekly_marketing["revenue"])
    out = weekly_marketing.groupby("channel", as_index=False).size().rename(columns={"size": "weeks"})
    out["pearson_r"] = round(r, 4)
    out["r_squared"] = round(r**2, 4)
    return out.sort_values("pearson_r", ascending=False)
