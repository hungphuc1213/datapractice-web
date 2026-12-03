## Approach

1. One comprehension per key.
2. A set comprehension removes repeated duplicate names.
3. `sum(1 for ... if ...)` counts.

## Reference solution

```python
def catalog_health(products):
    names = [p["name"] for p in products]
    return {
        "missing_price": [p["sku"] for p in products if p["price"] is None],
        "duplicate_names": sorted({n for n in names if names.count(n) > 1}),
        "top_rated": [p["name"] for p in sorted(products, key=lambda p: (-p["rating"], p["name"]))[:3]],
        "in_stock_pct": round(100 * sum(1 for p in products if p["stock"] > 0) / len(products), 1),
    }
```

## Common mistakes

- duplicate_names lists a name once per extra copy (no set)
- in_stock_pct as a ratio (0.62) instead of a percent

## Try it yourself

Close this tab, rewrite `catalog_health` from memory, **Run** it on the sample data and **Submit**.
