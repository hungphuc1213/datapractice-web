## Approach

1. Text comparison goes character by character: day first, so it is wrong across months.
2. Convert with `strptime` and compare the datetimes.

## Reference solution

```python
from datetime import datetime


def late_shipments(shipments):
    fmt = "%d/%m/%Y"
    return [s["parcel"] for s in shipments
            if datetime.strptime(s["delivered"], fmt) > datetime.strptime(s["promised"], fmt)]
```

## Common mistakes

- compares 'DD/MM/YYYY' strings: '03/03/2026' < '28/02/2026' as text

## Try it yourself

Close this tab, rewrite `late_shipments` from memory, **Run** it on the sample data and **Submit**.
