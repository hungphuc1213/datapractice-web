# Expected verdict: WA
# Bug: Uses the two-sided critical value 1.96 for a one-sided question
# Bug (vi): Dùng giá trị tới hạn hai phía 1.96 cho câu hỏi một phía
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"].agg(n="count", mean_min="mean", sd_min="std").reset_index()
    g["t_stat"] = (g["mean_min"] - 30) / (g["sd_min"] / np.sqrt(g["n"]))
    g["breach"] = np.where(g["t_stat"] > 1.96, "yes", "no")
    g["mean_min"] = g["mean_min"].round(2)
    g["t_stat"] = g["t_stat"].round(3)
    return g[["city", "n", "mean_min", "t_stat", "breach"]].sort_values("city")
