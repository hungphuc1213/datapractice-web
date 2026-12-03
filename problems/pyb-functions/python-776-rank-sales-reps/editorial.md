## Approach

1. Build (name, attainment) tuples.
2. Sort with a key `(-attainment, name)`: minus sorts numbers high→low, names stay A→Z.

## Reference solution

```python
def rank_reps(reps):
    rows = [(r["name"], round(r["actual"] / r["target"], 3)) for r in reps]
    return sorted(rows, key=lambda x: (-x[1], x[0]))
```

## Common mistakes

- ranks by actual sales
- uses reverse=True on (attainment, name): ties come Z→A

## Try it yourself

Close this tab, rewrite `rank_reps` from memory, **Run** it on the sample data and **Submit**.
