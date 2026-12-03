## Approach

1. `d.get(key, default)` returns the default when the key is missing.

## Reference solution

```python
def lookup_prices(price_list, skus):
    prices = []
    for s in skus:
        prices.append(price_list.get(s, 0))
    return prices
```

## Common mistakes

- skips unknown codes instead of using 0

## Try it yourself

Close this tab, rewrite `lookup_prices` from memory, **Run** it on the sample data and **Submit**.
