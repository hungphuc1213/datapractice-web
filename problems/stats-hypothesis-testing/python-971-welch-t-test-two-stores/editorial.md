## Approach

1. Split `amount` by store.
2. `Series.var()` is the sample variance; divide by n to get each squared standard error.
3. t is the difference in means over the combined standard error; df follows the Welch formula.
4. Compare |t| with 1.96 and round at the end.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    a = orders.loc[orders["store"] == "A", "amount"]
    b = orders.loc[orders["store"] == "B", "amount"]
    va, vb = a.var() / len(a), b.var() / len(b)
    t = (a.mean() - b.mean()) / np.sqrt(va + vb)
    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    return pd.DataFrame(
        {
            "n_a": [len(a)],
            "n_b": [len(b)],
            "mean_a": [round(a.mean(), 2)],
            "mean_b": [round(b.mean(), 2)],
            "t_stat": [round(t, 3)],
            "df": [round(df, 1)],
            "significant": ["yes" if abs(t) > 1.96 else "no"],
        }
    )
```

## Common mistakes

- Uses n_A + n_B − 2 degrees of freedom (Student's test) instead of the Welch formula
- Uses population variances (ddof=0) in the t statistic

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
