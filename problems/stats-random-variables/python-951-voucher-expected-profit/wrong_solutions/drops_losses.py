# Expected verdict: WA
# Bug: Leaves out outcomes with a negative profit -> the voucher cost disappears from the expected value
# Bug (vi): Bỏ các hành vi có lợi nhuận âm -> chi phí voucher biến mất khỏi giá trị kỳ vọng
import numpy as np
import pandas as pd


def solve(outcomes):
    df = outcomes[outcomes["profit"] >= 0]
    df = df.assign(weighted=df["probability"] * df["profit"])
    out = df.groupby("campaign", as_index=False)["weighted"].sum().rename(columns={"weighted": "expected_profit"})
    out["expected_profit"] = out["expected_profit"].round(2)
    return out.sort_values("expected_profit", ascending=False)
