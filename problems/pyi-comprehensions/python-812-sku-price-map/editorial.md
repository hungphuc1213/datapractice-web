## Approach

1. `zip(a, b)` walks both lists together: (a[0], b[0]), (a[1], b[1])...
2. Turn the pairs into a dict.

## Reference solution

```python
def price_map(skus, prices):
    return {s: p for s, p in zip(skus, prices)}
```

## Common mistakes

- two `for` clauses pair every sku with every price: each sku keeps the last price
- keys and values swapped

## Try it yourself

Close this tab, rewrite `price_map` from memory, **Run** it on the sample data and **Submit**.
