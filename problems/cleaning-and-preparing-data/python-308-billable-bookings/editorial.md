## Approach

1. Turn blank names into NaN with `.str.strip().replace("", np.nan)` so that `dropna` sees them.
2. Parse the price with `to_numeric(errors="coerce")` (invalid text → NaN).
3. `dropna(subset=[...])` removes rows missing any of the listed columns. After that `technician_id` has no NaN left, so `astype(int)` works (it fails while NaN remain).

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    out = bookings[["booking_id", "technician_id"]].copy()
    out["name"] = bookings["customer_name"].str.strip().replace("", np.nan)
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    out = out.dropna(subset=["name", "technician_id", "price_usd"])
    out["technician_id"] = out["technician_id"].astype(int)
    return out[["booking_id", "name", "technician_id", "price_usd"]]
```

## Common mistakes

- Blank names ('' after strip) are not treated as missing
- Forgets technician_id in dropna → unassigned bookings stay (NaN technician)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
