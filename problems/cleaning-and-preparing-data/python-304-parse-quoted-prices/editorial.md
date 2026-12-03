## Approach

1. `str.replace("$", "", regex=False)` removes a literal character (with `regex=True`, `$` would mean end of text).
2. `pd.to_numeric(series, errors="coerce")` converts what it can and puts NaN where the text is not a number, instead of raising an error.
3. Keep the original text next to the parsed number so the result can be checked.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    cleaned = bookings["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    out = bookings[["booking_id", "price_text"]].copy()
    out["price_usd"] = pd.to_numeric(cleaned, errors="coerce")
    return out
```

## Common mistakes

- Replaces ',' with '.' → '1,200' becomes 1.2
- Forgets to remove '$' → every dollar price becomes NaN
- Turns invalid prices into 0 instead of NaN

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
