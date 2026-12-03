# Expected verdict: WA
# Bug: Weights by the number of responses (that is just the plain mean)
# Bug (vi): Đặt trọng số theo số câu trả lời (chính là mean đơn giản)
import numpy as np
import pandas as pd


def solve(responses, city_share):
    means = responses.groupby("city", as_index=False)["spend_k"].mean()
    m = means.merge(city_share, on="city")
    stratified = (m["spend_k"] * responses.groupby("city")["spend_k"].size().values).sum() / len(responses)
    simple = responses["spend_k"].mean()
    return pd.DataFrame([{
        "simple_mean": round(simple, 2),
        "stratified_mean": round(stratified, 2),
        "difference": round(simple - stratified, 2),
    }])
