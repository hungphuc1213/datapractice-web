## Approach

1. `int('120')` turns text into the number 120.
2. Convert each argument first, then add.

## Reference solution

```python
def add_text_numbers(a, b):
    return int(a) + int(b)
```

## Common mistakes

- adds the texts: '120' + '35' = '12035' (string concatenation)
- converts after concatenating: int('120' + '35') = 12035

## Try it yourself

Close this tab, rewrite `add_text_numbers` from memory, **Run** it on the sample data and **Submit**.
