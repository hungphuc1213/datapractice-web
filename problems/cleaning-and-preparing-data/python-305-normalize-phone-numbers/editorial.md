## Approach

1. `str.replace(r"\D", "", regex=True)` deletes every non-digit character (`\D` = not a digit).
2. Detect `84` + 11 digits and rebuild those numbers with `"0" + digits.str[2:]`; `Series.where(cond, other)` keeps values where cond is True and takes `other` elsewhere.
3. Finally `digits.where(valid)` puts NaN on numbers that are not 10 digits starting with 0.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    digits = bookings["phone"].str.replace(r"\D", "", regex=True)
    intl = digits.str.startswith("84") & (digits.str.len() == 11)
    digits = digits.where(~intl, "0" + digits.str[2:])
    valid = (digits.str.len() == 10) & digits.str.startswith("0")
    out = bookings[["booking_id", "phone"]].copy()
    out["phone_clean"] = digits.where(valid)
    return out
```

## Common mistakes

- Ignores the +84 country code → international formats become NaN
- No length check → too short / too long numbers are kept

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
