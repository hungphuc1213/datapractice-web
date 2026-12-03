## Approach

1. `left.merge(right, on="key", how="inner")` keeps only keys present in both tables.
2. Sessions whose `title_id` is not in `titles` disappear, as required.
3. Select the output columns.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(watch_sessions, titles):
    out = watch_sessions.merge(titles, on="title_id", how="inner")
    return out[["session_id", "user_id", "title_name", "genre", "minutes_watched"]]
```

## Common mistakes

- Left merge → sessions of removed titles stay with NaN names
- Outer merge → titles nobody watched appear as empty sessions

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
