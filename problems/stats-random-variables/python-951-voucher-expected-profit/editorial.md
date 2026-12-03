## Approach

1. E[X] = Σ p(x) × x: multiply each outcome's profit by its probability.
2. Sum the products per campaign.
3. Round and sort descending: the first row is the campaign to pick.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(outcomes):
    df = outcomes.assign(weighted=outcomes["probability"] * outcomes["profit"])
    out = df.groupby("campaign", as_index=False)["weighted"].sum().rename(columns={"weighted": "expected_profit"})
    out["expected_profit"] = out["expected_profit"].round(2)
    return out.sort_values("expected_profit", ascending=False)
```

## Common mistakes

- Averages the profits of the outcomes without weighting them by their probability
- Leaves out outcomes with a negative profit -> the voucher cost disappears from the expected value

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
