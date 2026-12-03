## Approach

1. With m tests at α = 0.05, expect about 0.05 · m false positives.
2. Bonferroni tests each at α / m: strict but simple.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(tests):
    m = len(tests)
    out = tests.copy()
    out["significant_raw"] = np.where(out["p_value"] < 0.05, "yes", "no")
    out["significant_bonferroni"] = np.where(out["p_value"] < 0.05 / m, "yes", "no")
    return out.sort_values("p_value")
```

## Common mistakes

- Multiplies alpha by m instead of dividing
- Divides by the number of raw-significant tests instead of all tests

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
