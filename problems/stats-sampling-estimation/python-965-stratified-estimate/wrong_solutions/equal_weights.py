# Expected verdict: WA
# Bug: Averages the city means with equal weights
# Bug (vi): Lấy trung bình các mean thành phố với trọng số bằng nhau
import numpy as np
import pandas as pd


def solve(responses, city_share):
    means = responses.groupby("city", as_index=False)["spend_k"].mean()
    m = means.merge(city_share, on="city")
    stratified = m["spend_k"].mean()
    simple = responses["spend_k"].mean()
    return pd.DataFrame([{
        "simple_mean": round(simple, 2),
        "stratified_mean": round(stratified, 2),
        "difference": round(simple - stratified, 2),
    }])
