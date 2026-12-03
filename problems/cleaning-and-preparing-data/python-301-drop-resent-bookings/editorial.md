## Approach

1. List the business columns (every column except `booking_id`) and pass them as `subset=`.
2. `drop_duplicates(keep="first")` keeps the first row of each group in the current order, so sort by `booking_id` first.
3. Select the three output columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    biz = ['customer_name', 'phone', 'city', 'service_type', 'technician_id', 'booked_at', 'price_text', 'technician_rating', 'status']
    kept = bookings.sort_values("booking_id").drop_duplicates(subset=biz, keep="first")
    return kept[["booking_id", "customer_name", "status"]]
```

## Common mistakes

- drop_duplicates() on every column → booking_id differs, nothing is dropped
- keep='last' → keeps the re-sent copy instead of the original
- keep=False → drops the original too

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
