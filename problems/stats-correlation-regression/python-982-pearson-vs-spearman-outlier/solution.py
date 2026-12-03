import numpy as np
import pandas as pd


def solve(stores):
    return pd.DataFrame(
        {
            "method": ["pearson", "spearman"],
            "r": [
                round(stores["staff"].corr(stores["revenue"]), 4),
                round(stores["staff"].rank().corr(stores["revenue"].rank()), 4),
            ],
        }
    )
