## Approach

1. One loop: clean the status, count returned orders, skip what is not completed.
2. Accumulate revenue, count and the two totals by city / product.
3. A helper `best_key(totals)` picks the top name with the tie rule.

## Reference solution

```python
def best_key(totals):
    return sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]


def dashboard(orders):
    revenue, count, returned = 0, 0, 0
    by_city, by_product = {}, {}
    for o in orders:
        status = o["status"].strip().lower()
        if status == "returned":
            returned += 1
        if status != "completed":
            continue
        amount = o["qty"] * o["price"]
        revenue += amount
        count += 1
        city = o["city"].strip().upper()
        by_city[city] = by_city.get(city, 0) + amount
        by_product[o["product"]] = by_product.get(o["product"], 0) + amount
    return {
        "revenue": revenue,
        "orders": count,
        "aov": round(revenue / count),
        "top_city": best_key(by_city),
        "top_product": best_key(by_product),
        "return_rate": round(returned / len(orders), 3),
    }
```

## Common mistakes

- return_rate divides by completed orders instead of all orders
- top_city without cleaning the city text

## Try it yourself

Close this tab, rewrite `dashboard` from memory, **Run** it on the sample data and **Submit**.
