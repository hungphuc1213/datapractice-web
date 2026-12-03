## Approach

1. Any calculation with NaN gives NaN.
2. `np.nan...` functions skip NaN; `np.isnan` finds them.

## Reference solution

```python
import numpy as np


def nan_summary(temps):
    return {"missing": int(np.isnan(temps).sum()), "mean": round(float(np.nanmean(temps)), 2), "max": float(np.nanmax(temps))}
```

## Common mistakes

- replaces NaN with 0 before averaging (pulls the mean down)

## Try it yourself

Close this tab, rewrite `nan_summary` from memory, **Run** it on the sample data and **Submit**.
