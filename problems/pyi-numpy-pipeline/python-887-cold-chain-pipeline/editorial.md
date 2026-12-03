## Approach

1. Group into lists per warehouse (NaN for missing).
2. Turn each list into an array; separate available values with `~np.isnan(arr)`.
3. Compute the KPIs with array methods and masks.

## Reference solution

```python
import numpy as np


def cold_chain_report(readings):
    groups = {}
    for r in readings:
        groups.setdefault(r["warehouse"], []).append(np.nan if r["temp"] is None else r["temp"])
    report = []
    for w in sorted(groups):
        arr = np.array(groups[w], dtype=float)
        missing = int(np.isnan(arr).sum())
        ok = arr[~np.isnan(arr)]
        alerts = int(((ok < 2) | (ok > 8)).sum())
        report.append({
            "warehouse": w,
            "readings": int(arr.size),
            "missing": missing,
            "mean": round(float(ok.mean()), 2),
            "max": float(ok.max()),
            "alerts": alerts,
            "status": "CHECK" if alerts > 2 or missing > 1 else "OK",
        })
    return report
```

## Common mistakes

- status uses `and` instead of `or`
- treats missing readings as 0 °C (they become alerts and lower the mean)

## Try it yourself

Close this tab, rewrite `cold_chain_report` from memory, **Run** it on the sample data and **Submit**.
