## Approach

1. Loop over `catalog.items()`.
2. Create an empty list the first time a category is seen, then append.
3. Sort when building the final dict.

## Reference solution

```python
def skus_by_category(catalog):
    groups = {}
    for sku, cat in catalog.items():
        if cat not in groups:
            groups[cat] = []
        groups[cat].append(sku)
    return {cat: sorted(groups[cat]) for cat in sorted(groups)}
```

## Common mistakes

- groups[cat] = sku keeps only the last code of each category
- does not sort categories and codes

## Try it yourself

Close this tab, rewrite `skus_by_category` from memory, **Run** it on the sample data and **Submit**.
