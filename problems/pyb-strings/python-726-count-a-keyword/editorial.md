## Approach

1. Lower-case each review.
2. `.count(keyword)` counts the occurrences in one review.
3. Add them up.

## Reference solution

```python
def count_keyword(reviews, keyword):
    total = 0
    for r in reviews:
        total += r.lower().count(keyword)
    return total
```

## Common mistakes

- counts only the lower-case spelling (FreeShip, FREESHIP are missed)
- counts reviews that contain the keyword, not occurrences

## Try it yourself

Close this tab, rewrite `count_keyword` from memory, **Run** it on the sample data and **Submit**.
