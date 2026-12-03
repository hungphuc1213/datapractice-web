## Approach

1. Chain keys for nested objects: `order['customer']['address']['city']`.
2. JSON `null` becomes `None`.

## Reference solution

```python
import json


def order_summary(json_text):
    order = json.loads(json_text)
    total = sum(i["qty"] * i["price"] for i in order["items"])
    if order["voucher"] is not None:
        total -= order["voucher"]["amount"]
    return {"order_id": order["order_id"], "city": order["customer"]["address"]["city"], "items": len(order["items"]), "total": total}
```

## Common mistakes

- forgets the voucher
- items = total quantity instead of item lines

## Try it yourself

Close this tab, rewrite `order_summary` from memory, **Run** it on the sample data and **Submit**.
