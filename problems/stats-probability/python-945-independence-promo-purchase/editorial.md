## Approach

1. P(buy | promo): keep the rows with saw_promo = 1, then take the mean of purchased.
2. Independence means lift ≈ 1; a lift of 1.6 means promo viewers buy 60% more often (correlation, not proof of cause).

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(visits):
    rows = []
    for ch, g in visits.groupby("channel"):
        p_buy = g["purchased"].mean()
        p_buy_promo = g.loc[g["saw_promo"] == 1, "purchased"].mean()
        lift = p_buy_promo / p_buy
        rows.append({"channel": ch, "p_buy": round(p_buy, 3), "p_buy_given_promo": round(p_buy_promo, 3),
                     "lift": round(lift, 2), "independent": "yes" if abs(lift - 1) < 0.1 else "no"})
    return pd.DataFrame(rows).sort_values("channel")
```

## Common mistakes

- Computes P(promo | buy) instead of P(buy | promo)
- Uses the joint P(promo and buy) instead of the conditional

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
