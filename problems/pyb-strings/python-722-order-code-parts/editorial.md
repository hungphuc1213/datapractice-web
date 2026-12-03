## Approach

1. `c.split('-')` returns the three parts.
2. Unpack them into three variables.
3. Convert the number with `int()`.

## Reference solution

```python
def code_parts(codes):
    result = []
    for c in codes:
        city, number, warehouse = c.split("-")
        result.append((city, int(number), warehouse))
    return result
```

## Common mistakes

- keeps the order number as text '00123'
- slices a fixed length for the city (c[:2]): breaks for 3-letter cities like 'HCM'

## Try it yourself

Close this tab, rewrite `code_parts` from memory, **Run** it on the sample data and **Submit**.
