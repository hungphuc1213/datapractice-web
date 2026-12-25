## Approach

1. Calculate the monthly gross profit per account once and use it twice.
2. The average lifetime is 1 / churn.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(channels):
    d = channels.copy()
    d["cac"] = d["spend"] / d["new_customers"].where(d["new_customers"] > 0)
    profit = d["arpa"] * d["gross_margin_pct"] / 100
    d["payback_months"] = d["cac"] / profit
    d["ltv"] = profit / (d["monthly_churn_pct"] / 100)
    d["ltv_cac"] = d["ltv"] / d["cac"]
    d["advice"] = np.select([d["cac"].isna(), (d["ltv_cac"] >= 3) & (d["payback_months"] <= 12), d["ltv_cac"] < 1], ["No customers yet", "Invest more", "Stop"], "Improve first")
    d["cac"] = d["cac"].round(0)
    d["ltv"] = d["ltv"].round(0)
    d["payback_months"] = d["payback_months"].round(1)
    d["ltv_cac"] = d["ltv_cac"].round(2)
    return d[["channel", "cac", "payback_months", "ltv", "ltv_cac", "advice"]].sort_values("channel")
```

## Common mistakes

- Uses the whole revenue and forgets hosting and support
- Looks only at LTV/CAC and ignores how long the cash is tied up

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
