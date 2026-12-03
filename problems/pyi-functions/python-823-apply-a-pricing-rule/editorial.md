## Approach

1. Call `rule(p)` for each price.
2. Do not decide what the rule does: the caller gives it.

## Reference solution

```python
def apply_rule(prices, rule):
    return [round(rule(p)) for p in prices]
```

## Common mistakes

- applies the rule to the first price only
- ignores the rule and returns the prices

## Try it yourself

Close this tab, rewrite `run_rules` from memory, **Run** it on the sample data and **Submit**.
