## Approach

1. Arithmetic on an array applies to every element.
2. `np.round(arr, 1)` rounds every element.

## Reference solution

```python
import numpy as np


def to_fahrenheit(temps):
    return np.round(temps * 9 / 5 + 32, 1).tolist()
```

## Common mistakes

- uses × 5 / 9 (the inverse conversion)

## Try it yourself

Close this tab, rewrite `to_fahrenheit` from memory, **Run** it on the sample data and **Submit**.
