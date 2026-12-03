## Approach

1. Create an empty list.
2. Loop over the books and append the title when stock is positive.

## Reference solution

```python
def in_stock_titles(books):
    result = []
    for b in books:
        if b["stock"] > 0:
            result.append(b["title"])
    return result
```

## Common mistakes

- removes items while looping over the same list: books right after a removed one are skipped
- keeps stock >= 0, i.e. every book

## Try it yourself

Close this tab, rewrite `in_stock_titles` from memory, **Run** it on the sample data and **Submit**.
