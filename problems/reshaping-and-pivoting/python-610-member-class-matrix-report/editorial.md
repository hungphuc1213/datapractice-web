## Approach

1. Pivot attendance to one row per member, one column per class.
2. Row-wise `sum(axis=1)` and `idxmax(axis=1)` on the class columns (columns are alphabetical, so ties go to the first one).
3. Melt the survey to long, average per member (NaN skipped), and `map` it onto the member index.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(class_attendance, member_survey):
    wide = class_attendance.pivot_table(index="member_id", columns="class_type", values="visits", aggfunc="sum", fill_value=0)
    wide.columns.name = None
    classes = list(wide.columns)
    wide["total"] = wide[classes].sum(axis=1)
    wide["favourite"] = wide[classes].idxmax(axis=1)
    scores = member_survey.melt(id_vars="member_id", value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], value_name="score").groupby("member_id")["score"].mean()
    wide["avg_score"] = wide.index.map(scores).astype(float).round(2)
    return wide.reset_index().sort_values("member_id")
```

## Common mistakes

- Counts skipped questions as 0 in the average
- aggfunc='count' → counts weeks instead of visits

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
