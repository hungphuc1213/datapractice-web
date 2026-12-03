## Approach

1. Inside an f-string, `{a:,}` adds the separators.
2. Append ` đ` after the number.

## Reference solution

```python
def format_vnd(amounts):
    return [f"{a:,} đ" for a in amounts]
```

## Common mistakes

- forgets the thousands separator: '1250000 đ'
- uses {a:,.2f}: shows '.00' that invoices do not have

## Try it yourself

Close this tab, rewrite `format_vnd` from memory, **Run** it on the sample data and **Submit**.
