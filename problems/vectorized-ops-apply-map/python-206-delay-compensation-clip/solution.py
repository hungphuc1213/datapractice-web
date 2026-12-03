import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["voucher_usd"] = ((flights["delay_min"] - 60) * 2).clip(lower=0, upper=200).fillna(200)
    return out
