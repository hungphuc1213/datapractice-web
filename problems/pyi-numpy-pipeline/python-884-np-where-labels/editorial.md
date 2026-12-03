## Approach

1. `np.where(cond, a, b)` picks a where cond is True, else b.
2. Nest them from the most severe label.

## Reference solution

```python
import numpy as np


def temp_labels(temps):
    alert = (temps < 0) | (temps > 10)
    warning = (temps < 2) | (temps > 8)
    return np.where(alert, "alert", np.where(warning, "warning", "ok")).tolist()
```

## Common mistakes

- checks warning before alert: alerts are labelled warning

## Try it yourself

Close this tab, rewrite `temp_labels` from memory, **Run** it on the sample data and **Submit**.
