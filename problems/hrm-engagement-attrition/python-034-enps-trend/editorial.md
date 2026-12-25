## Approach

1. Turn each answer into +100, 0 or −100: the mean is the eNPS.
2. `where` hides small groups.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(answers, teams):
    a = answers.copy()
    a["v"] = np.select([a["score"] >= 9, a["score"] <= 6], [100.0, -100.0], 0.0)
    g = a.groupby(["team", "year"])["v"].agg(["mean", "size"]).unstack("year")
    enps = g["mean"].where(g["size"] >= 5)
    out = teams.set_index("team")
    out["enps_2025"] = enps[2025].round(1)
    out["enps_2026"] = enps[2026].round(1)
    out["change"] = (enps[2026] - enps[2025]).round(1)
    rate = g["size"][2026] / out["employees"] * 100
    out["response_2026_pct"] = rate.round(1)
    out["note"] = np.select([enps[2026].reindex(out.index).isna(), rate < 50], ["hidden, fewer than 5 answers", "low response, compare with care"], "")
    return out.reset_index().sort_values("team")[["team", "enps_2025", "enps_2026", "change", "response_2026_pct", "note"]]
```

## Common mistakes

- Publishes the score of three people
- Counts 7 and 8 as detractors

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
