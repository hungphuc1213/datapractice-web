## Approach

1. `name.split()` splits on any run of spaces and drops the empty parts.
2. `' '.join(...)` glues the words with one space.
3. `.title()` capitalises every word.

## Reference solution

```python
def clean_names(names):
    cleaned = []
    for name in names:
        cleaned.append(" ".join(name.split()).title())
    return cleaned
```

## Common mistakes

- only strip(): the extra spaces **inside** the name stay
- uses capitalize(): only the first word gets a capital letter

## Try it yourself

Close this tab, rewrite `clean_names` from memory, **Run** it on the sample data and **Submit**.
