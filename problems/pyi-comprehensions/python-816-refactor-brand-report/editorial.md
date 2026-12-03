## Approach

1. Filter once into `good`.
2. A set comprehension gives the brands; a dict comprehension builds the result.

## Reference solution

```python
def brand_report(products):
    good = [p for p in products if p["rating"] >= 4.0]
    brands = sorted({p["brand"] for p in good})
    return {b: round(sum(p["price"] for p in good if p["brand"] == b) / sum(1 for p in good if p["brand"] == b))
            for b in brands}
```

## Common mistakes

- averages every product, not only those rated 4.0+
- uses > 4.0 instead of >= 4.0

## Try it yourself

Close this tab, rewrite `brand_report` from memory, **Run** it on the sample data and **Submit**.
