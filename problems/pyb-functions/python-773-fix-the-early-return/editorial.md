## Approach

1. `return` ends the function immediately.
2. Move it after the loop (same indentation as `for`).

## Reference solution

```python
def team_sales(reps):
    total = 0
    for r in reps:
        total += r["actual"]
    return total
```

## Common mistakes

- `return` is inside the loop: the function stops after the first rep

## Try it yourself

Close this tab, rewrite `team_sales` from memory, **Run** it on the sample data and **Submit**.
