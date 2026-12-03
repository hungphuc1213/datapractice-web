## Approach

1. Do the steps in order on one DataFrame: deduplicate first (otherwise copies inflate every number), then clean city and status, then parse prices.
2. Filter completed bookings and drop rows without a valid price.
3. Aggregate with named aggregation: `groupby("city", as_index=False).agg(completed_jobs=("booking_id", "count"), revenue_usd=("price_usd", "sum"))`, round and sort.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(bookings):
    biz = ['customer_name', 'phone', 'city', 'service_type', 'technician_id', 'booked_at', 'price_text', 'technician_rating', 'status']
    df = bookings.sort_values("booking_id").drop_duplicates(subset=biz, keep="first").copy()
    city_map = {"ho chi minh city": "Ho Chi Minh City", "hcmc": "Ho Chi Minh City", "saigon": "Ho Chi Minh City",
                "ha noi": "Hanoi", "hanoi": "Hanoi", "da nang": "Da Nang", "danang": "Da Nang", "can tho": "Can Tho"}
    df["city"] = df["city"].str.strip().str.lower().map(city_map).fillna("Unknown")
    status_map = {"completed": "completed", "complete": "completed", "done": "completed",
                  "cancelled": "cancelled", "canceled": "cancelled", "cancel": "cancelled", "pending": "pending", "new": "pending"}
    df = df[df["status"].str.strip().str.lower().map(status_map) == "completed"]
    price = df["price_text"].str.replace("$", "", regex=False).str.replace(",", "", regex=False)
    df["price_usd"] = pd.to_numeric(price, errors="coerce")
    df = df.dropna(subset=["price_usd"])
    out = df.groupby("city", as_index=False).agg(completed_jobs=("booking_id", "count"), revenue_usd=("price_usd", "sum"))
    out["revenue_usd"] = out["revenue_usd"].round(2)
    return out.sort_values(["revenue_usd", "city"], ascending=[False, True])
```

## Common mistakes

- Skips the deduplication step → re-sent bookings are counted twice
- Filters the raw status == 'Completed' → 'done', 'COMPLETE' and 'completed' are lost

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
