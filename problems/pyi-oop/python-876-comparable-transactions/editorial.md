## Approach

1. `order=True` compares the fields in declaration order.
2. Put a computed `sort_key` first and exclude the others from comparison.

## Reference solution

```python
from dataclasses import dataclass, field


@dataclass(order=True)
class Transaction:
    sort_key: tuple = field(init=False, repr=False)
    txn_id: str = field(compare=False)
    date: str = field(compare=False)
    amount: int = field(compare=False)

    def __post_init__(self):
        self.sort_key = (self.date, -self.amount)
```

## Common mistakes

- order=True without a sort key compares txn_id first
- sort key (date, amount): smallest first on the same date

## Try it yourself

Close this tab, rewrite `run_sort` from memory, **Run** it on the sample data and **Submit**.
