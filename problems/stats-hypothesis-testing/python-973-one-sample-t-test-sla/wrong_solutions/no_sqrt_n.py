# Expected verdict: WA
# Bug: Divides by s instead of the standard error s / √n
# Bug (vi): Chia cho s thay vì sai số chuẩn s / √n
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"].agg(n="count", mean_min="mean", sd_min="std").reset_index()
    g["t_stat"] = (g["mean_min"] - 30) / g["sd_min"]
    g["breach"] = np.where(g["t_stat"] > 1.645, "yes", "no")
    g["mean_min"] = g["mean_min"].round(2)
    g["t_stat"] = g["t_stat"].round(3)
    return g[["city", "n", "mean_min", "t_stat", "breach"]].sort_values("city")
