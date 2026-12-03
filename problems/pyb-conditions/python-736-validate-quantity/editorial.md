## Approach

1. Check `None` first with `is None` (comparing None with a number fails).
2. Then `<= 0`, else ok.

## Reference solution

```python
def check_quantities(quantities):
    labels = []
    for q in quantities:
        if q is None:
            labels.append("missing")
        elif q <= 0:
            labels.append("invalid")
        else:
            labels.append("ok")
    return labels
```

## Common mistakes

- `if not q` treats 0 as missing (0 is falsy)
- uses q < 0: a quantity of 0 is accepted

## Try it yourself

Close this tab, rewrite `check_quantities` from memory, **Run** it on the sample data and **Submit**.
