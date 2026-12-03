## Approach

1. Compute n, the mean and the sample sd of `amount`.
2. se = sd / √n measures how much the sample mean would move between samples.
3. The 95% interval is mean ± 1.96 × se; round only at the end.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    a = orders["amount"]
    n, mean, sd = len(a), a.mean(), a.std()
    se = sd / np.sqrt(n)
    out = pd.DataFrame(
        {"n": [n], "mean": [mean], "sd": [sd], "se": [se], "ci_low": [mean - 1.96 * se], "ci_high": [mean + 1.96 * se]}
    )
    return out.round(2)
```

## Common mistakes

- Divides the sd by n instead of √n -> the interval is far too narrow
- Uses the population sd (ddof=0) for a sample

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
