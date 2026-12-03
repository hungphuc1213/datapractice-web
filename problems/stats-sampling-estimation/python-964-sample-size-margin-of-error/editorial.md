## Approach

1. Margin E = 1.96 · √(p(1 − p) / n); solve for n.
2. Round up: 384.2 respondents means 385.
3. Halving the margin needs four times the sample.

## Reference solution

```python
import numpy as np
import pandas as pd


import math


def solve(surveys):
    out = surveys.copy()
    e = out["margin_pct"] / 100
    p = out["expected_rate"]
    out["sample_size"] = [math.ceil(1.96 ** 2 * pi * (1 - pi) / ei ** 2) for pi, ei in zip(p, e)]
    out["sample_size_worst_case"] = [math.ceil(1.96 ** 2 * 0.25 / ei ** 2) for ei in e]
    return out.sort_values("survey")
```

## Common mistakes

- Rounds to the nearest integer instead of up
- Forgets to turn the margin into a fraction (divides by 100 twice)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
