## Approach

1. Negative indexes count from the end: `p[-3:]` is the last 3 characters.
2. `'*' * n` repeats a star n times.

## Reference solution

```python
def mask_phones(phones):
    masked = []
    for p in phones:
        masked.append("*" * (len(p) - 3) + p[-3:])
    return masked
```

## Common mistakes

- p[:3] keeps the first 3 digits instead of the last 3
- always 3 stars: the masked number is shorter than the phone number

## Try it yourself

Close this tab, rewrite `mask_phones` from memory, **Run** it on the sample data and **Submit**.
