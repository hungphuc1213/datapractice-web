## Approach

1. `set(list)` removes duplicates.
2. `len()` counts what is left.

## Reference solution

```python
def unique_customers(customer_ids):
    return len(set(customer_ids))
```

## Common mistakes

- returns the number of receipts (len of the list)

## Try it yourself

Close this tab, rewrite `unique_customers` from memory, **Run** it on the sample data and **Submit**.
