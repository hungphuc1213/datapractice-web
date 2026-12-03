## Approach

1. `sorted(prices, reverse=True)` returns a new list from high to low.
2. `[:3]` keeps the first three.

## Reference solution

```python
def top3(prices):
    ordered = sorted(prices, reverse=True)
    return ordered[:3]
```

## Common mistakes

- forgets reverse=True: returns the 3 cheapest books
- takes [-3:] of the ascending list: right books, wrong order

## Try it yourself

Close this tab, rewrite `top3` from memory, **Run** it on the sample data and **Submit**.
