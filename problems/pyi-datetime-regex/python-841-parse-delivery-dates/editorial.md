## Approach

1. `strptime(text, '%d/%m/%Y')` reads the text; `%d` day, `%m` month, `%Y` 4-digit year.
2. `strftime('%Y-%m-%d')` writes it back.

## Reference solution

```python
from datetime import datetime


def to_iso(dates):
    return [datetime.strptime(d, "%d/%m/%Y").strftime("%Y-%m-%d") for d in dates]
```

## Common mistakes

- parses with %m/%d/%Y: day and month swapped

## Try it yourself

Close this tab, rewrite `to_iso` from memory, **Run** it on the sample data and **Submit**.
