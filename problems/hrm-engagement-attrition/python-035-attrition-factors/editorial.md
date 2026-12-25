## Approach

1. A boolean mask per factor; `~mask` is the comparison group.
2. The mean of a 0/1 column is a rate.
3. A higher rate is a connection, not yet a cause.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    factors = {"Compa-ratio below 0.85": e["compa_ratio"] < 0.85, "Manager changed twice or more": e["manager_changes"] >= 2, "No promotion for 3 years": e["years_since_promotion"] >= 3}
    rows = []
    for name, yes in factors.items():
        a, b = e.loc[yes, "left_within_12m"], e.loc[~yes, "left_within_12m"]
        rows.append((name, len(a), round(a.mean() * 100, 1), round(b.mean() * 100, 1), round(a.mean() / b.mean(), 2)))
    return pd.DataFrame(rows, columns=["factor", "employees", "rate_with_pct", "rate_without_pct", "times_higher"]).sort_values("times_higher", ascending=False)
```

## Common mistakes

- Asks how many leavers have the factor, which only shows how common it is
- Compares with all employees, who include the group itself

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
