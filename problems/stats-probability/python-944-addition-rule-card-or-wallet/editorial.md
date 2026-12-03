## Approach

1. A 0/1 column's mean is a probability.
2. P(both) comes from the product of the two flags on each row, then the mean.
3. The overlap is counted twice in P(card) + P(wallet), so subtract it once.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(payments):
    g = payments.assign(both=payments["used_card"] * payments["used_wallet"]).groupby("month")
    out = pd.DataFrame({
        "p_card": g["used_card"].mean(),
        "p_wallet": g["used_wallet"].mean(),
        "p_both": g["both"].mean(),
    })
    out["p_card_or_wallet"] = out["p_card"] + out["p_wallet"] - out["p_both"]
    return out.round(3).reset_index().sort_values("month")
```

## Common mistakes

- Adds P(card) and P(wallet) without subtracting the overlap
- Assumes independence: P(both) = P(card) × P(wallet)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
