## Approach

1. Replace `except:` with `except ValueError:`: the code now crashes with `KeyError: 'amout'`.
2. Fix the key name.

## Reference solution

```python
def parse_txn_amounts(txns):
    out = []
    for t in txns:
        try:
            out.append(int(t["amount"]))
        except ValueError:
            out.append(None)
    return out
```

## Common mistakes

- `except:` catches the KeyError of the typo `t['amout']`, so every row becomes None

## Try it yourself

Close this tab, rewrite `parse_txn_amounts` from memory, **Run** it on the sample data and **Submit**.
