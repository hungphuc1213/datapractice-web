# Expected verdict: WA
# Bug: Only caps the top -> short delays get negative vouchers
# Bug (vi): Chỉ chặn trên -> chuyến trễ ít bị voucher âm
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["voucher_usd"] = ((flights["delay_min"] - 60) * 2).clip(upper=200).fillna(200)
    return out
