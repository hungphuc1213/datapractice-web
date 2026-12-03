## Approach

1. Arrays have methods for common statistics.
2. Convert NumPy numbers with `float()` / `int()` for a clean result.

## Reference solution

```python
def temp_stats(temps):
    return (int(temps.size), round(float(temps.mean()), 2), float(temps.min()), float(temps.max()))
```

## Common mistakes

- uses the median instead of the mean

## Try it yourself

Close this tab, rewrite `temp_stats` from memory, **Run** it on the sample data and **Submit**.
