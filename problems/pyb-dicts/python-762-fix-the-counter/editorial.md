## Approach

1. When the key exists, add 1 to its value (`+= 1`).
2. Otherwise create it with 1.

## Reference solution

```python
def count_items(items):
    counts = {}
    for it in items:
        if it in counts:
            counts[it] += 1
        else:
            counts[it] = 1
    return counts
```

## Common mistakes

- `counts[it] = 1` overwrites the count instead of adding 1

## Try it yourself

Close this tab, rewrite `count_items` from memory, **Run** it on the sample data and **Submit**.
