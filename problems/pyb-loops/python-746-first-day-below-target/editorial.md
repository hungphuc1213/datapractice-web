## Approach

1. `enumerate(sales, start=1)` gives day numbers from 1.
2. `return` inside the loop stops at the first match.
3. After the loop, nothing was found: return -1.

## Reference solution

```python
def first_below(sales, target):
    for i, s in enumerate(sales, start=1):
        if s < target:
            return i
    return -1
```

## Common mistakes

- keeps looping: returns the last day below target
- returns the 0-based position

## Try it yourself

Close this tab, rewrite `first_below` from memory, **Run** it on the sample data and **Submit**.
