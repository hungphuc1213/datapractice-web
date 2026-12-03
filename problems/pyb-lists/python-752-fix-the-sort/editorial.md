## Approach

1. `list.sort()` changes the list and returns `None`.
2. `sorted(list)` returns a new sorted list: return that.

## Reference solution

```python
def sorted_titles(titles):
    return sorted(titles)
```

## Common mistakes

- `titles = titles.sort()`: .sort() sorts in place and returns None
- sorts Z→A

## Try it yourself

Close this tab, rewrite `sorted_titles` from memory, **Run** it on the sample data and **Submit**.
