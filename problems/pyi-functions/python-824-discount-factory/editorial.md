## Approach

1. Define an inner function that uses `pct` from the outer one (a closure).
2. Return the inner function itself, without calling it.

## Reference solution

```python
def make_discount(pct):
    def apply(price):
        return round(price * (1 - pct / 100))
    return apply
```

## Common mistakes

- the returned function gives the discount amount instead of the new price

## Try it yourself

Close this tab, rewrite `run_offers` from memory, **Run** it on the sample data and **Submit**.
