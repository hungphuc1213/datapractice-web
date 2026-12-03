## Approach

1. Sum users, conversions and refunds per variant over every day.
2. Compute both rates per variant and the pooled z for conversion.
3. Roll out only when the primary metric wins **and** the guardrail holds; one condition is not enough.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(ab_daily):
    t = ab_daily.groupby("variant")[["users", "conversions", "refunds"]].sum()
    cr = t["conversions"] / t["users"]
    refund = t["refunds"] / t["conversions"]
    pooled = t["conversions"].sum() / t["users"].sum()
    z = (cr["B"] - cr["A"]) / np.sqrt(pooled * (1 - pooled) * (1 / t.loc["A", "users"] + 1 / t.loc["B", "users"]))
    ok = z > 1.96 and refund["B"] <= 1.10 * refund["A"]
    return pd.DataFrame(
        {
            "cr_a": [round(cr["A"], 4)],
            "cr_b": [round(cr["B"], 4)],
            "z_stat": [round(z, 3)],
            "refund_rate_a": [round(refund["A"], 4)],
            "refund_rate_b": [round(refund["B"], 4)],
            "decision": ["rollout" if ok else "hold"],
        }
    )
```

## Common mistakes

- Decides from the z-test alone -> rolls out a variant that makes refunds much worse
- Averages daily conversion and refund rates instead of dividing the totals

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
