## Approach

1. Count orders per customer with `groupby('customer_id')`.
2. The sample space is the set of customers, so the denominator is the number of customers.
3. Count customers with 2+ orders, divide and round.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(orders):
    per_customer = orders.groupby("customer_id")["order_id"].count()
    customers = len(per_customer)
    repeat = int((per_customer >= 2).sum())
    return pd.DataFrame(
        {"customers": [customers], "repeat_customers": [repeat], "repeat_rate": [round(repeat / customers, 4)]}
    )
```

## Common mistakes

- Divides by the number of orders instead of the number of customers
- Counts customers with more than 2 orders (> 2) instead of 2 or more

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
