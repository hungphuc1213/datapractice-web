import numpy as np
import pandas as pd


LABELS = ["0-99", "100-199", "200-299", "300-399", "400-499", "500+"]


def solve(products):
    band = pd.cut(
        products["price"], bins=[0, 100, 200, 300, 400, 500, np.inf], right=False, labels=LABELS
    )
    counts = band.value_counts().reindex(LABELS, fill_value=0)
    out = pd.DataFrame({"price_band": LABELS, "products": counts.to_numpy()})
    out["share_pct"] = (out["products"] / len(products) * 100).round(2)
    return out
