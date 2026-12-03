## Approach

1. `str.split("|")` turns each cell into a list.
2. `explode("goal")` makes one row per list item, repeating the other columns.
3. Drop duplicate (member, goal) pairs, then `value_counts()`.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(member_survey):
    g = member_survey[["member_id", "goals"]].dropna()
    g = g.assign(goal=g["goals"].str.split("|")).explode("goal").drop_duplicates(["member_id", "goal"])
    out = g["goal"].value_counts().rename_axis("goal").reset_index(name="members")
    return out.sort_values(["members", "goal"], ascending=[False, True])
```

## Common mistakes

- No de-duplication → a goal ticked twice counts twice
- Counts whole goal strings instead of single goals

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
