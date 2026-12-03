## Approach

1. Keep the best value and its position while looping with `enumerate`.
2. Replace them only when a day is strictly better (`>`).
3. Add 1 to the index for the day number.

## Reference solution

```python
def best_day(sales):
    best_i, best_v = 0, sales[0]
    for i, v in enumerate(sales):
        if v > best_v:
            best_i, best_v = i, v
    return (best_i + 1, best_v)
```

## Common mistakes

- uses >=: returns the last best day instead of the first
- returns the 0-based index (day 1 shows as 0)

## Try it yourself

Close this tab, rewrite `best_day` from memory, **Run** it on the sample data and **Submit**.
