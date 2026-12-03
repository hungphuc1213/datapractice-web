## Approach

1. Outer loop over orders, inner loop over `items.split(';')`.
2. In a comprehension the `for` clauses appear in the same order as nested loops.

## Reference solution

```python
def order_lines(orders):
    return [
        (o["order_id"], item.split(":")[0], int(item.split(":")[1]))
        for o in orders
        for item in o["items"].split(";")
    ]
```

## Common mistakes

- keeps the quantity as text
- keeps only the first item of each order

## Try it yourself

Close this tab, rewrite `order_lines` from memory, **Run** it on the sample data and **Submit**.
