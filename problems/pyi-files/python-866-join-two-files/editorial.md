## Approach

1. Load the JSON into a dict keyed by restaurant id.
2. For each CSV row, `.get(id, {})` then `.get('name')` returns None when missing.

## Reference solution

```python
import csv
import io
import json


def join_files(orders_csv, restaurants_json):
    restaurants = json.loads(restaurants_json)
    rows = []
    for r in csv.DictReader(io.StringIO(orders_csv)):
        info = restaurants.get(r["restaurant"], {})
        rows.append({"order_id": r["order_id"], "restaurant_name": info.get("name"), "city": info.get("city"),
                     "amount": int(r["qty"]) * int(r["price"])})
    return rows
```

## Common mistakes

- drops orders whose restaurant is missing (inner join)

## Try it yourself

Close this tab, rewrite `join_files` from memory, **Run** it on the sample data and **Submit**.
