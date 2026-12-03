## Approach

1. Sort first.
2. Use `n // 2` for the middle position; check `n % 2` for odd / even.

## Reference solution

```python
def median_price(prices):
    s = sorted(prices)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2
```

## Common mistakes

- takes the middle of the unsorted list
- for an even count returns s[n // 2] only

## Try it yourself

Close this tab, rewrite `median_price` from memory, **Run** it on the sample data and **Submit**.
