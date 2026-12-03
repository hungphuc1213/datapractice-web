## Approach

1. Multiply the two arguments with `*`.
2. Return the result with `return`.

## Reference solution

```python
def order_total(price, qty):
    total = price * qty
    return total
```

## Common mistakes

- returns the total as text (str(total)): '155000' is not 155000
- adds price and quantity instead of multiplying

## Try it yourself

Close this tab, rewrite `order_total` from memory, **Run** it on the sample data and **Submit**.
