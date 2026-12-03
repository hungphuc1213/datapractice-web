## Approach

1. Mean per city (stratum), merge the population shares.
2. Weight each stratum mean by its share of the population, not of the sample.

## Reference solution

```python
import numpy as np
import pandas as pd


def solve(responses, city_share):
    means = responses.groupby("city", as_index=False)["spend_k"].mean()
    m = means.merge(city_share, on="city")
    stratified = (m["spend_k"] * m["population_share"]).sum()
    simple = responses["spend_k"].mean()
    return pd.DataFrame([{
        "simple_mean": round(simple, 2),
        "stratified_mean": round(stratified, 2),
        "difference": round(simple - stratified, 2),
    }])
```

## Common mistakes

- Averages the city means with equal weights
- Weights by the number of responses (that is just the plain mean)

## Try it yourself

Close this tab, rewrite `solve` from memory in the editor, then **Run** it on the sample data and **Submit**. Reading a solution is not the same as being able to write it.
