## Approach

1. Read with DictReader, group with `setdefault`.
2. `json.dumps(obj, sort_keys=True)` serialises with keys in A→Z order.

## Reference solution

```python
import csv
import io
import json


def to_json(csv_text):
    result = {}
    for r in csv.DictReader(io.StringIO(csv_text)):
        s = result.setdefault(r["restaurant"], {"orders": 0, "revenue": 0})
        s["orders"] += 1
        s["revenue"] += int(r["qty"]) * int(r["price"])
    return json.dumps(result, sort_keys=True)
```

## Common mistakes

- returns the dict, not JSON text
- revenue adds the price without the quantity

## Try it yourself

Close this tab, rewrite `to_json` from memory, **Run** it on the sample data and **Submit**.
