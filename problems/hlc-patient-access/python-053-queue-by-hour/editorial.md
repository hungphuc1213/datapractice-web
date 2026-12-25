## Approach

1. Sort first, then use a loop: each hour depends on the one before.
2. `min` makes sure that nobody is treated twice and that free time cannot be saved.
3. Reset the queue when the date changes.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(hours):
    d = hours.sort_values(["visit_date", "hour"]).reset_index(drop=True)
    d["capacity"] = d["doctors"] * 4
    waiting, treated = [], []
    queue, today = 0, None
    for row in d.itertuples():
        if row.visit_date != today:
            queue, today = 0, row.visit_date
        seen = min(queue + row.arrivals, row.capacity)
        queue = queue + row.arrivals - seen
        treated.append(seen)
        waiting.append(queue)
    d["treated"] = treated
    d["waiting_end"] = waiting
    d["wait_estimate_min"] = (d["waiting_end"] / d["capacity"] * 60).round(0)
    return d[["visit_date", "hour", "arrivals", "capacity", "treated", "waiting_end", "wait_estimate_min"]]
```

## Common mistakes

- Looks at each hour alone: the queue of the hour before vanishes
- Lets free capacity of the early morning reduce the later queue
- Carries the queue into the next morning

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
