## Approach

1. `io.StringIO(text)` makes the text behave like an open file.
2. `csv.DictReader` uses the header line as the keys.
3. Convert the numeric fields.

## Reference solution

```python
import csv
import io


def parse_orders(csv_text):
    rows = []
    for r in csv.DictReader(io.StringIO(csv_text)):
        r["qty"] = int(r["qty"])
        r["price"] = int(r["price"])
        rows.append(r)
    return rows
```

## Common mistakes

- keeps qty and price as text
- skips the first data row (thinks it is the header)

## Try it yourself

Close this tab, rewrite `parse_orders` from memory, **Run** it on the sample data and **Submit**.
