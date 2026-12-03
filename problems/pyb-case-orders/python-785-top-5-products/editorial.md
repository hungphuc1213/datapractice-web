## Approach

1. Revenue per product in a dict.
2. `sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:5]`.

## Reference solution

```python
def top_products(orders):
    revenue = {}
    for o in orders:
        if o["status"].strip().lower() == "completed":
            revenue[o["product"]] = revenue.get(o["product"], 0) + o["qty"] * o["price"]
    ranked = sorted(revenue.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[:5]
```

## Common mistakes

- ranks by quantity sold
- sorts ascending: the 5 weakest products

## Try it yourself

Close this tab, rewrite `top_products` from memory, **Run** it on the sample data and **Submit**.
