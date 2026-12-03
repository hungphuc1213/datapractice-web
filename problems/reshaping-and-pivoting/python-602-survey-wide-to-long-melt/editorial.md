## Approach

1. `melt` turns columns into rows: `id_vars` stay as they are, every `value_vars` column becomes one row with its name in `var_name` and its value in `value_name`.
2. Strip the prefix with `str.replace("score_", "")`.
3. Drop missing scores and sort.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(member_survey):
    long = member_survey.melt(id_vars=["member_id", "gym"], value_vars=['score_trainers', 'score_equipment', 'score_cleanliness', 'score_value'], var_name="aspect", value_name="score")
    long["aspect"] = long["aspect"].str.replace("score_", "", regex=False)
    long = long.dropna(subset=["score"])
    return long.sort_values(["member_id", "aspect"])
```

## Common mistakes

- Keeps skipped questions as NaN rows
- Keeps the 'score_' prefix in aspect

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
