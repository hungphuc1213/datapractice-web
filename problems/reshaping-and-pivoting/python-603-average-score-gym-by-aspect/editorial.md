## Approach

1. Option A: `groupby("gym")[score columns].mean()` and rename. Option B (shown here): melt to long, then `pivot_table` back to wide.
2. Means skip NaN by default, which is what the task wants.
3. Round, clear the columns name and reset the index.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(member_survey):
    long = member_survey.melt(id_vars="gym", value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], var_name="aspect", value_name="score")
    long["aspect"] = long["aspect"].str.replace("score_", "", regex=False)
    out = long.pivot_table(index="gym", columns="aspect", values="score", aggfunc="mean").round(2)
    out.columns.name = None
    return out.reset_index().sort_values("gym")
```

## Common mistakes

- Fills skipped answers with 0 → drags cleanliness down
- Uses the median instead of the mean

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
