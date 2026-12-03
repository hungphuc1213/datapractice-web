## Approach

1. A function hands a value back with `return`.
2. `print` only shows it; the caller receives `None`.

## Reference solution

```python
def commission(amount):
    return round(amount * 0.05)


def commissions(sales):
    return [commission(s) for s in sales]
```

## Common mistakes

- commission() prints the value instead of returning it: every item becomes None

## Try it yourself

Close this tab, rewrite `commissions` from memory, **Run** it on the sample data and **Submit**.
