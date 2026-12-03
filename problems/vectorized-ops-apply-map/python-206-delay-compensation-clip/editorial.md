## Approach

1. Compute the raw amount for the whole column: `(delay_min - 60) * 2`.
2. `clip(lower=0, upper=200)` limits every value to the range in one call.
3. NaN stays NaN through arithmetic and clip; replace it with `fillna(200)` at the end.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["voucher_usd"] = ((flights["delay_min"] - 60) * 2).clip(lower=0, upper=200).fillna(200)
    return out
```

## Common mistakes

- Only caps the top → short delays get negative vouchers
- Cancelled flights get 0 instead of 200
- Forgets the 200 USD cap

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
