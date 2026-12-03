## Approach

1. Clean step by step: strip, remove units, drop `.00`, remove separators.
2. `try: int(s)` / `except ValueError: None`.

## Reference solution

```python
def parse_amount(text):
    s = text.strip().replace("VND", "").replace("đ", "").strip()
    if s.endswith(".00"):
        s = s[:-3]
    s = s.replace(".", "").replace(",", "")
    try:
        return int(s)
    except ValueError:
        return None


def parse_amounts(texts):
    return [parse_amount(t) for t in texts]
```

## Common mistakes

- removes '.' before handling '.00': '99,000.00' becomes 9900000
- returns 0 for text that is not a number

## Try it yourself

Close this tab, rewrite `parse_amounts` from memory, **Run** it on the sample data and **Submit**.
