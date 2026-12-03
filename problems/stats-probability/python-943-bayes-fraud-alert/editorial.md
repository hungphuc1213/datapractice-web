## Approach

1. P(alert) adds the true alerts (fraud and flagged) and the false alerts (not fraud but flagged).
2. Bayes: P(fraud | alert) = P(alert | fraud) × P(fraud) / P(alert).
3. With a rare event, most alerts are false even for a very sensitive model: that is the base-rate effect.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(alert_models):
    df = alert_models.copy()
    p_alert = df["sensitivity"] * df["fraud_rate"] + df["false_positive_rate"] * (1 - df["fraud_rate"])
    out = pd.DataFrame({
        "model": df["model"],
        "alert_rate_pct": (p_alert * 100).round(3),
        "precision_pct": (df["sensitivity"] * df["fraud_rate"] / p_alert * 100).round(2),
        "alerts_per_10k": (p_alert * 10000).round(1),
    })
    return out.sort_values(["precision_pct", "model"], ascending=[False, True])
```

## Common mistakes

- Reports the sensitivity as the precision (ignores the base rate)
- P(alert) uses false_positive_rate × fraud_rate instead of × (1 − fraud_rate)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
