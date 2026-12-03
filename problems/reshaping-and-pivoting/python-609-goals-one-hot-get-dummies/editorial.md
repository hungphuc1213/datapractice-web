## Approach

1. `Series.str.get_dummies(sep="|")` splits each cell and creates one indicator column per distinct item, 1 when present.
2. Rename the columns with a list comprehension.
3. `pd.concat([...], axis=1)` puts `member_id` and the indicators side by side (same index).

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(member_survey):
    d = member_survey["goals"].str.get_dummies(sep="|")
    d.columns = ["goal_" + c.replace(" ", "_") for c in d.columns]
    return pd.concat([member_survey[["member_id"]], d], axis=1)
```

## Common mistakes

- pd.get_dummies on the whole text → one column per combination of goals
- Forgets the goal_ prefix and the underscores

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
