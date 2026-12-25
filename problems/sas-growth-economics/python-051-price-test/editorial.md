## Approach

1. Calculate the rate, the revenue per visitor and the squared error per row.
2. `pivot` puts A and B next to each other.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(price_tests):
    d = price_tests.copy()
    p = d["buyers"] / d["visitors"]
    d["rpv"] = p * d["price"]
    d["se2"] = d["price"] ** 2 * p * (1 - p) / d["visitors"]
    w = d.pivot(index="product", columns="variant", values=["price", "rpv", "se2"])
    diff = w["rpv"]["B"] - w["rpv"]["A"]
    se = (w["se2"]["A"] + w["se2"]["B"]) ** 0.5
    out = pd.DataFrame({"rpv_a": w["rpv"]["A"], "rpv_b": w["rpv"]["B"], "difference": diff, "low": diff - 1.96 * se, "high": diff + 1.96 * se})
    out["decision"] = np.select([out["low"] > 0, out["high"] < 0], ["Use the new price", "Keep the old price"], "Not clear yet")
    return out.round(3).reset_index().sort_values("product")
```

## Common mistakes

- Picks the higher number and ignores the uncertainty
- Compares conversion rates, so a higher price can never win

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
