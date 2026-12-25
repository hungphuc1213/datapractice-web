## Approach

1. A pivot table for the averages and one for the counts.
2. Keep only the levels with both genders.
3. The weights are the women, because the question is how much they lose.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    avg = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="mean")
    n = e.pivot_table(index="level", columns="gender", values="salary", aggfunc="size", fill_value=0)
    both = (n["F"] > 0) & (n["M"] > 0)
    gap = ((avg["M"] - avg["F"]) / avg["M"] * 100)[both]
    w = n["F"][both]
    men, women = e.loc[e["gender"] == "M", "salary"].mean(), e.loc[e["gender"] == "F", "salary"].mean()
    raw = (men - women) / men * 100
    adj = (gap * w).sum() / w.sum()
    return pd.DataFrame({"metric": ["Unadjusted gap", "Adjusted gap", "Explained by level"], "value_pct": [round(raw, 2), round(adj, 2), round(raw - adj, 2)]})
```

## Common mistakes

- Gives every level the same weight, also one with very few women
- Divides by the salary of women

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
