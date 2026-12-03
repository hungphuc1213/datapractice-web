## Approach

1. Sort the rules by priority once.
2. A helper applies one rule; loop over the rules for each price.
3. Apply the floor with `max(current, p * 0.5)`.

## Reference solution

```python
def apply_one(price, rule):
    if rule["kind"] == "pct":
        return price * (1 - rule["value"] / 100)
    return price - rule["value"]


def promotions(prices, rules):
    ordered = sorted(rules, key=lambda r: r["priority"])
    names = "+".join(r["name"] for r in ordered)
    result = []
    for p in prices:
        current = p
        for r in ordered:
            current = apply_one(current, r)
        result.append((p, round(max(current, p * 0.5)), names))
    return result
```

## Common mistakes

- no 50% floor
- percent rules use the original price, not the current one

## Try it yourself

Close this tab, rewrite `promotions` from memory, **Run** it on the sample data and **Submit**.
