## Approach

1. `min()` and `max()` work on a list.
2. Return the three values in a tuple, in the asked order.

## Reference solution

```python
def price_range(prices):
    low = min(prices)
    high = max(prices)
    return (low, high, high - low)
```

## Common mistakes

- uses the first and last item instead of min and max
- computes low - high (negative)

## Try it yourself

Close this tab, rewrite `price_range` from memory, **Run** it on the sample data and **Submit**.
