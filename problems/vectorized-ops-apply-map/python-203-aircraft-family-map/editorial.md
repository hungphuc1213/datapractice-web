## Approach

1. `Series.map(dict)` looks up every value in the dictionary.
2. Values that are not keys of the dictionary become NaN.
3. `fillna("Other")` replaces those NaN.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(flights):
    makers = {"A320": "Airbus", "A321": "Airbus", "B737": "Boeing", "B787": "Boeing", "ATR72": "ATR", "E190": "Embraer"}
    out = flights[["flight_id", "aircraft"]].copy()
    out["manufacturer"] = flights["aircraft"].map(makers).fillna("Other")
    return out
```

## Common mistakes

- map without fillna → unknown codes become NaN instead of 'Other'
- Uses replace → unknown codes keep their own code instead of 'Other'

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
