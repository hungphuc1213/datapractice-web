## Approach

1. Write `attainment(actual, target)` with the zero check first.
2. Call it in a dict comprehension or a loop.

## Reference solution

```python
def attainment(actual, target):
    if target == 0:
        return None
    return round(actual / target, 3)


def attainments(reps):
    return {r["name"]: attainment(r["actual"], r["target"]) for r in reps}
```

## Common mistakes

- returns 0 for a target of 0 instead of None
- returns a percentage (× 100)

## Try it yourself

Close this tab, rewrite `attainments` from memory, **Run** it on the sample data and **Submit**.
