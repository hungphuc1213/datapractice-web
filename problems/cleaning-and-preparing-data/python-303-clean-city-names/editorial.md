## Approach

1. Normalize before mapping: `str.strip()` removes outer spaces, `str.lower()` removes case differences. A blank value becomes `''`.
2. `map(dict)` translates every known variant; unknown keys (including `''` and NaN) become NaN.
3. Finish with `fillna("Unknown")`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    city = bookings["city"].str.strip().str.lower()
    mapping = {"ho chi minh city": "Ho Chi Minh City", "hcmc": "Ho Chi Minh City", "saigon": "Ho Chi Minh City",
               "ha noi": "Hanoi", "hanoi": "Hanoi", "da nang": "Da Nang", "danang": "Da Nang", "can tho": "Can Tho"}

    out = bookings[["booking_id"]].copy()
    out["city_clean"] = city.map(mapping).fillna("Unknown")
    return out
```

## Common mistakes

- Forgets strip() → ' Saigon ' and 'Hanoi ' become Unknown
- Only strips and title-cases → 'Hcmc' and 'Saigon' stay separate cities

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
