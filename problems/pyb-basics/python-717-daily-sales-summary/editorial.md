## Approach

1. Compute the revenue first: the other two numbers use it.
2. VAT inside a VAT-included amount: revenue − revenue / (1 + rate).
3. Build the dict with the three keys.

## Reference solution

```python
def day_summary(price, cups, cost_per_cup, vat_rate):
    revenue = price * cups
    vat = round(revenue - revenue / (1 + vat_rate))
    profit = revenue - vat - cost_per_cup * cups
    return {"revenue": revenue, "vat": vat, "profit": profit}
```

## Common mistakes

- computes VAT as revenue × rate, as if prices excluded VAT
- forgets to remove VAT from the profit

## Try it yourself

Close this tab, rewrite `day_summary` from memory, **Run** it on the sample data and **Submit**.
