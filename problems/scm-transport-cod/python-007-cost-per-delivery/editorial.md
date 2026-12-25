## Approach

1. Sum the cost on `routes` alone, before any merge.
2. Count distinct orders: the same order can appear on several routes.
3. Divide by results (deliveries), not by activity (stops).

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(routes, stops):
    s = stops.merge(routes[["route_id", "hub"]], on="route_id")
    cost = routes.groupby("hub")["route_cost"].sum()
    g = s.groupby("hub")
    orders = g["order_id"].nunique()
    done = s[s["outcome"] == "delivered"].groupby("hub")["order_id"].nunique()
    first = s[(s["attempt_no"] == 1) & (s["outcome"] == "delivered")].groupby("hub")["order_id"].nunique()
    out = pd.DataFrame({
        "orders": orders, "delivered_orders": done,
        "first_attempt_pct": (first / orders * 100).round(2),
        "cost_per_delivery": (cost / done).round(0),
    }).reset_index()
    return out.sort_values(["cost_per_delivery", "hub"], ascending=[False, True])
```

## Common mistakes

- Sums the route cost after the merge: a route with 10 stops is paid 10 times
- Divides by all stops, so failed attempts look useful
- Divides first-attempt successes by all attempts

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
