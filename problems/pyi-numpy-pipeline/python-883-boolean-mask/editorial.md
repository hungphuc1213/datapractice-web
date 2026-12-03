## Approach

1. Comparisons on arrays give boolean arrays.
2. Combine with `|` (or) / `&` (and), with parentheses.
3. `mask.sum()` counts the True values.

## Reference solution

```python
def out_of_range(temps):
    mask = (temps < 2) | (temps > 8)
    count = int(mask.sum())
    return (count, round(100 * count / temps.size, 1))
```

## Common mistakes

- uses & instead of |: no reading is below 2 and above 8
- uses <= 2 / >= 8

## Try it yourself

Close this tab, rewrite `out_of_range` from memory, **Run** it on the sample data and **Submit**.
