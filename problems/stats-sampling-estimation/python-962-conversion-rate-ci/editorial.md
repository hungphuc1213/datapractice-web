## Approach

1. Sum sessions and conversions per channel first, then divide: that is the pooled rate.
2. The standard error of a proportion is √(p(1 − p) / n), where n counts sessions.
3. Build the interval, round and sort.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(daily_traffic):
    g = daily_traffic.groupby("channel", as_index=False)[["sessions", "conversions"]].sum()
    p = g["conversions"] / g["sessions"]
    se = np.sqrt(p * (1 - p) / g["sessions"])
    out = pd.DataFrame(
        {
            "channel": g["channel"],
            "sessions": g["sessions"],
            "conversion_rate": p.round(4),
            "ci_low": (p - 1.96 * se).round(4),
            "ci_high": (p + 1.96 * se).round(4),
        }
    )
    return out.sort_values("conversion_rate", ascending=False)
```

## Common mistakes

- Averages the daily conversion rates -> a quiet day weighs as much as a busy one
- Uses the number of days as n in the standard error instead of the number of sessions

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
