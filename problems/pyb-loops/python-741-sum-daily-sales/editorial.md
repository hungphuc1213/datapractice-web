## Approach

1. Accumulator pattern: `total = 0`, then `total += s` for each item.

## Reference solution

```python
def total_sales(sales):
    total = 0
    for s in sales:
        total += s
    return total
```

## Common mistakes

- sets total = 0 inside the loop: only the last day is kept
- loops over sales[1:]: the first day is missing

## Try it yourself

Close this tab, rewrite `total_sales` from memory, **Run** it on the sample data and **Submit**.
