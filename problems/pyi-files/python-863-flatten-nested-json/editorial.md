## Approach

1. Loop over the parsed list.
2. Read each nested field and give it a flat name.
3. Guard the optional voucher with a conditional expression.

## Reference solution

```python
import json


def flatten_orders(json_text):
    rows = []
    for o in json.loads(json_text):
        c = o["customer"]
        rows.append({
            "order_id": o["order_id"],
            "restaurant_id": o["restaurant_id"],
            "customer_name": c["name"],
            "customer_city": c["address"]["city"],
            "customer_district": c["address"]["district"],
            "voucher_code": o["voucher"]["code"] if o["voucher"] else None,
        })
    return rows
```

## Common mistakes

- voucher_code keeps the whole voucher object

## Try it yourself

Close this tab, rewrite `flatten_orders` from memory, **Run** it on the sample data and **Submit**.
