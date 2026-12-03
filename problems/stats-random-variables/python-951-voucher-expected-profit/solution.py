import numpy as np
import pandas as pd


def solve(outcomes):
    df = outcomes.assign(weighted=outcomes["probability"] * outcomes["profit"])
    out = df.groupby("campaign", as_index=False)["weighted"].sum().rename(columns={"weighted": "expected_profit"})
    out["expected_profit"] = out["expected_profit"].round(2)
    return out.sort_values("expected_profit", ascending=False)
