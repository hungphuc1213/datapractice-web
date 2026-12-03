## Hướng làm

1. Sai số biên E = 1.96 · √(p(1 − p) / n); giải ra n.
2. Làm tròn lên: cần 384,2 người nghĩa là 385 người.
3. Giảm sai số biên một nửa cần cỡ mẫu gấp bốn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


import math


def solve(surveys):
    out = surveys.copy()
    e = out["margin_pct"] / 100
    p = out["expected_rate"]
    out["sample_size"] = [math.ceil(1.96 ** 2 * pi * (1 - pi) / ei ** 2) for pi, ei in zip(p, e)]
    out["sample_size_worst_case"] = [math.ceil(1.96 ** 2 * 0.25 / ei ** 2) for ei in e]
    return out.sort_values("survey")
```

## Lỗi thường gặp

- Làm tròn đến số nguyên gần nhất thay vì làm tròn lên
- Đổi sai sai số biên sang tỷ lệ (chia 100 hai lần)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
