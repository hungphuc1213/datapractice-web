## Approach

1. `if/elif` stops at the first true condition.
2. So test the highest threshold first.

## Reference solution

```python
def tiers(spends):
    result = []
    for s in spends:
        if s >= 10_000_000:
            result.append("Gold")
        elif s >= 5_000_000:
            result.append("Silver")
        else:
            result.append("Member")
    return result
```

## Common mistakes

- checks Silver first: every Gold customer stops at the Silver test

## Try it yourself

Close this tab, rewrite `tiers` from memory, **Run** it on the sample data and **Submit**.
