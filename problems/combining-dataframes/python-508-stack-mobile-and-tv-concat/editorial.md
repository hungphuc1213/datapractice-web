## Approach

1. `assign(source="...")` returns a copy with a new constant column.
2. `pd.concat([a, b])` stacks DataFrames vertically, keeping the order of the list.
3. `ignore_index=True` builds a new 0..n-1 index instead of keeping the old labels.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(watch_sessions):
    mobile = watch_sessions[watch_sessions["device"] == "Mobile"].assign(source="mobile_team")
    tv = watch_sessions[watch_sessions["device"] == "TV"].assign(source="tv_team")
    out = pd.concat([mobile, tv], ignore_index=True)
    return out[["session_id", "device", "minutes_watched", "source"]]
```

## Common mistakes

- Uses an outer merge → rows are re-sorted by the shared columns instead of stacked in order
- Stacks TV first

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
