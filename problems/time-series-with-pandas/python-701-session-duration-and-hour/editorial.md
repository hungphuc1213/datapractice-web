## Approach

1. Subtracting two datetime columns gives a Timedelta column; `.dt.total_seconds() // 60` converts it to whole minutes, across midnight too.
2. `.dt.hour` and `.dt.day_name()` extract parts of a datetime.
3. Cast the minutes to int.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    out = charging_sessions[["session_id"]].copy()
    out["duration_min"] = ((charging_sessions["end_time"] - charging_sessions["start_time"]).dt.total_seconds() // 60).astype(int)
    out["start_hour"] = charging_sessions["start_time"].dt.hour
    out["weekday"] = charging_sessions["start_time"].dt.day_name()
    return out
```

## Common mistakes

- Subtracts the minute fields → ignores hours and days
- Compares clock times only → sessions crossing midnight get negative durations

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
