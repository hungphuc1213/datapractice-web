## Approach

1. Nested loop (or nested comprehension): orders, then items.

## Reference solution

```python
import json


def line_items(json_text):
    return [(o["order_id"], i["dish"], i["qty"], i["qty"] * i["price"]) for o in json.loads(json_text) for i in o["items"]]
```

## Common mistakes

- amount = unit price
- keeps only the first item of each order

## Try it yourself

Close this tab, rewrite `line_items` from memory, **Run** it on the sample data and **Submit**.
