## Approach

1. Turn both lists into sets.
2. `&` intersection, `-` difference.
3. Count with `len()`.

## Reference solution

```python
def customer_flow(march, april):
    m, a = set(march), set(april)
    return {"returning": len(m & a), "new": len(a - m), "lost": len(m - a)}
```

## Common mistakes

- swaps new and lost (march - april is lost, not new)
- uses | (union) for returning customers

## Try it yourself

Close this tab, rewrite `customer_flow` from memory, **Run** it on the sample data and **Submit**.
