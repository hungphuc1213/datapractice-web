## Approach

1. Compute the profit of one cup.
2. Divide the fixed cost by it.
3. Round up with `math.ceil` (add `import math`).

## Reference solution

```python
import math


def break_even(fixed_cost, price, unit_cost):
    profit_per_cup = price - unit_cost
    return math.ceil(fixed_cost / profit_per_cup)
```

## Common mistakes

- uses round(): 1250.3 cups becomes 1250, which does not cover the cost
- divides by the price instead of the profit per cup

## Try it yourself

Close this tab, rewrite `break_even` from memory, **Run** it on the sample data and **Submit**.
