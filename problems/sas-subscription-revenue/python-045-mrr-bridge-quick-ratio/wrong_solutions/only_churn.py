# Expected verdict: WA
# Bug: Forgets customers who reduced their plan
# Bug (vi): Bỏ quên khách hạ gói
import numpy as np
import pandas as pd


def solve(movements, opening):
    t = movements.pivot_table(index="month", columns="type", values="amount", aggfunc="sum")
    t = t.reindex(columns=["new", "reactivation", "expansion", "contraction", "churn"]).fillna(0).sort_index()
    gain = t["new"] + t["reactivation"] + t["expansion"]
    loss = t["churn"]
    closing = opening["mrr"].iloc[0] + (gain - loss).cumsum()
    start = closing - (gain - loss)
    out = pd.DataFrame({"opening_mrr": start, "gained": gain, "lost": loss, "closing_mrr": closing})
    out["growth_pct"] = ((closing / start - 1) * 100).round(1)
    out["quick_ratio"] = (gain / loss.where(loss > 0)).round(2)
    return out.reset_index()
