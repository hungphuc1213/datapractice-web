## Approach

1. Loop over `store_a + store_b`.
2. Append a title only `if t not in merged`.

## Reference solution

```python
def merge_catalogs(store_a, store_b):
    merged = []
    for t in store_a + store_b:
        if t not in merged:
            merged.append(t)
    return merged
```

## Common mistakes

- concatenates the lists and keeps duplicates
- uses sorted(set(...)): no duplicates but the order changes

## Try it yourself

Close this tab, rewrite `merge_catalogs` from memory, **Run** it on the sample data and **Submit**.
