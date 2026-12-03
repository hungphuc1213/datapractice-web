## Approach

1. `*prices` collects every positional argument into a tuple.
2. `len(prices)` is the group size.

## Reference solution

```python
def group_price(*prices):
    total = sum(prices)
    if len(prices) >= 4:
        total = total * 0.9
    return round(total)
```

## Common mistakes

- discount from 3 tickets
- returns the average ticket price

## Try it yourself

Close this tab, rewrite `run_groups` from memory, **Run** it on the sample data and **Submit**.
