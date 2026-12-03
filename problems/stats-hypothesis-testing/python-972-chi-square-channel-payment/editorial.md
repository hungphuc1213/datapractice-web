## Approach

1. `pd.crosstab` builds the observed table.
2. `np.outer(row_totals, col_totals) / n` gives every expected count at once.
3. Sum (O − E)² / E over all cells; compare with the critical value of df = (r − 1)(c − 1).

## Reference solution

```python
import numpy as np
import pandas as pd


CRITICAL = {1: 3.841, 2: 5.991, 3: 7.815, 4: 9.488, 5: 11.070, 6: 12.592, 8: 15.507, 9: 16.919}


def solve(orders):
    obs = pd.crosstab(orders["channel"], orders["payment"])
    n = obs.values.sum()
    exp = np.outer(obs.sum(axis=1), obs.sum(axis=0)) / n
    chi2 = float(((obs.values - exp) ** 2 / exp).sum())
    df = (obs.shape[0] - 1) * (obs.shape[1] - 1)
    crit = CRITICAL[df]
    return pd.DataFrame([{"chi2": round(chi2, 3), "df": df, "critical_value": crit, "related": "yes" if chi2 > crit else "no"}])
```

## Common mistakes

- Uses the same expected count for every cell (grand total / number of cells)
- Takes df = number of cells − 1 (and the critical value of that df)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
