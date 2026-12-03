## Approach

1. An if/elif/else chain picks the base fee.
2. A **separate** `if` adds the surcharge.

## Reference solution

```python
def zone_fees(orders):
    fees = []
    for o in orders:
        if o["zone"] == "inner":
            fee = 15000
        elif o["zone"] == "outer":
            fee = 25000
        else:
            fee = 40000
        if o["weight"] > 3:
            fee += 10000
        fees.append(fee)
    return fees
```

## Common mistakes

- puts the weight check in the same if/elif chain: heavy inner parcels lose their base fee
- forgets the heavy-parcel surcharge

## Try it yourself

Close this tab, rewrite `zone_fees` from memory, **Run** it on the sample data and **Submit**.
