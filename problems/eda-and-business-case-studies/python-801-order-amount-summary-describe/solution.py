import numpy as np
import pandas as pd


def solve(orders):
    d = orders["amount_usd"].describe()
    d = d.rename({"25%": "p25", "50%": "median", "75%": "p75"})
    out = d[["count", "mean", "std", "min", "p25", "median", "p75", "max"]].round(2)
    return out.rename_axis("stat").reset_index(name="value")
