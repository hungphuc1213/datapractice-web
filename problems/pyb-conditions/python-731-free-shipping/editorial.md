## Approach

1. `if v >= 300000:` is the free-shipping case.
2. `else` covers every other order.

## Reference solution

```python
def shipping_fees(order_values):
    fees = []
    for v in order_values:
        if v >= 300000:
            fees.append(0)
        else:
            fees.append(30000)
    return fees
```

## Common mistakes

- uses > instead of >=: a 300,000 đ order is charged
- the condition is reversed: big orders pay, small ones are free

## Try it yourself

Close this tab, rewrite `shipping_fees` from memory, **Run** it on the sample data and **Submit**.
