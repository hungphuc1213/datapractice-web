## Approach

1. `\d{6}` = exactly six digits; `\b` = word boundary so 7 digits do not match.
2. `re.findall(pattern, text)` returns every match.

## Reference solution

```python
import re


def order_codes(messages):
    codes = []
    for m in messages:
        codes.extend(re.findall(r"\bSS-\d{6}\b", m))
    return codes
```

## Common mistakes

- accepts any number of digits (\d+)
- uses re.IGNORECASE: 'ss-123456' is accepted

## Try it yourself

Close this tab, rewrite `order_codes` from memory, **Run** it on the sample data and **Submit**.
