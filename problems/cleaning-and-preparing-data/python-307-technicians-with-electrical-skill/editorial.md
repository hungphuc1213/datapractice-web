## Approach

1. Write a small parser: split on a regular expression `[;,]`, `strip()` and `lower()` every piece, drop empty pieces; a missing value gives an empty list.
2. `skills.str.len()` counts the items of each list.
3. Test membership of the exact word with `"electrical" in list` (not a substring search).

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(technicians):
    import re

    def parse(text):
        if pd.isna(text):
            return []
        parts = [p.strip().lower() for p in re.split(r"[;,]", text)]
        return [p for p in parts if p]

    skills = technicians["skills"].apply(parse)
    out = technicians[["technician_id", "full_name"]].copy()
    out["skill_count"] = skills.str.len()
    return out[skills.apply(lambda s: "electrical" in s)]
```

## Common mistakes

- Substring search → 'electrician-helper' counts as electrical
- Counts empty pieces → a trailing ';' adds a skill
- Does not lower-case → 'Electrical' and 'ELECTRICAL' are missed

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
