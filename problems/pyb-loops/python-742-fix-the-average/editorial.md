## Approach

1. Guard the empty case first: `if len(sales) == 0: return 0`.
2. Divide by `len(sales)`, not `len(sales) - 1`.

## Reference solution

```python
def average_sales(sales):
    if len(sales) == 0:
        return 0
    total = 0
    for s in sales:
        total += s
    return round(total / len(sales))
```

## Common mistakes

- divides by len(sales) - 1

## Try it yourself

Close this tab, rewrite `average_sales` from memory, **Run** it on the sample data and **Submit**.
