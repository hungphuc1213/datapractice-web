## Approach

1. Put the division in `try`, return None in `except ZeroDivisionError`.

## Reference solution

```python
def success_rates(pairs):
    rates = []
    for p in pairs:
        try:
            rates.append(round(p["success"] / p["total"], 4))
        except ZeroDivisionError:
            rates.append(None)
    return rates
```

## Common mistakes

- uses 0 instead of None when there are no attempts

## Try it yourself

Close this tab, rewrite `success_rates` from memory, **Run** it on the sample data and **Submit**.
