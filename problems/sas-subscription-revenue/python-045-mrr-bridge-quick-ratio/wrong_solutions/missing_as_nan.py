# Expected verdict: WA
# Bug: A month without contraction becomes NaN instead of 0
# Bug (vi): Tháng không có contraction thành NaN thay vì 0
import numpy as np
import pandas as pd


def solve(movements, opening):
    t = movements.pivot_table(index="month", columns="type", values="amount", aggfunc="sum")
    t = t.reindex(columns=["new", "reactivation", "expansion", "contraction", "churn"]).sort_index()
    gain = t["new"] + t["reactivation"] + t["expansion"]
    loss = t["contraction"] + t["churn"]
    closing = opening["mrr"].iloc[0] + (gain - loss).cumsum()
    start = closing - (gain - loss)
    out = pd.DataFrame({"opening_mrr": start, "gained": gain, "lost": loss, "closing_mrr": closing})
    out["growth_pct"] = ((closing / start - 1) * 100).round(1)
    out["quick_ratio"] = (gain / loss.where(loss > 0)).round(2)
    return out.reset_index()
