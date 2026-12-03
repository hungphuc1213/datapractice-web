## Approach

1. Each product is a dict: read `p['category']`, `p['size']`, `p['color']`.
2. Slice `[:3]`, glue with an f-string, then `.upper()`.

## Reference solution

```python
def build_skus(products):
    skus = []
    for p in products:
        sku = f"{p['category'][:3]}-{p['size']}-{p['color'][:3]}"
        skus.append(sku.upper())
    return skus
```

## Common mistakes

- forgets .upper(): 'shi-m-bla'
- joins the parts without '-'

## Try it yourself

Close this tab, rewrite `build_skus` from memory, **Run** it on the sample data and **Submit**.
