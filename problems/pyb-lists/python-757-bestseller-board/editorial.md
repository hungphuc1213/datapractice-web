## Approach

1. Compute (title, revenue) pairs.
2. `sorted(..., key=lambda r: (-r[1], r[0]))` sorts by revenue desc, then title.
3. `enumerate` gives the rank.

## Reference solution

```python
def bestseller_board(books):
    rows = [(b["title"], b["sold"] * b["price"]) for b in books]
    rows = sorted(rows, key=lambda r: (-r[1], r[0]))
    return [(i + 1, title, revenue) for i, (title, revenue) in enumerate(rows[:5])]
```

## Common mistakes

- sorts by revenue only: tied books keep the input order
- ranks by copies sold instead of revenue

## Try it yourself

Close this tab, rewrite `bestseller_board` from memory, **Run** it on the sample data and **Submit**.
