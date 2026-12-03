## Approach

1. `def f(x, rate=0.02):` makes `rate` optional.
2. Use `rate` in the calculation.

## Reference solution

```python
def bonuses(sales, rate=0.02):
    return [round(s * rate) for s in sales]
```

## Common mistakes

- default rate 0.2 (20%) instead of 0.02

## Try it yourself

Close this tab, rewrite `bonuses` from memory, **Run** it on the sample data and **Submit**.
