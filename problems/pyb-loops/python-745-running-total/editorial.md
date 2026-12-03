## Approach

1. Keep a running total.
2. Append it to the result list **after** adding each day.

## Reference solution

```python
def running_total(sales):
    result = []
    total = 0
    for s in sales:
        total += s
        result.append(total)
    return result
```

## Common mistakes

- appends before adding: shifted by one day and starts at 0
- returns only the final total

## Try it yourself

Close this tab, rewrite `running_total` from memory, **Run** it on the sample data and **Submit**.
