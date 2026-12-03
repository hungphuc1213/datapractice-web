## Hướng làm

1. P(X ≥ k) dễ tính nhất qua phần bù: 1 − P(X ≤ k − 1).
2. `range(k)` cho 0 … k − 1.
3. `math.comb(n, i)` là số cách chọn i lượt chuyển đổi.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


import math


def solve(campaigns):
    rows = []
    for _, r in campaigns.iterrows():
        n, p, k = int(r["visits"]), float(r["conv_rate"]), int(r["target"])
        below = sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k))
        rows.append({"campaign": r["campaign"], "expected_conversions": round(n * p, 2), "p_at_least_target": round(1 - below, 4)})
    return pd.DataFrame(rows).sort_values(["p_at_least_target", "campaign"], ascending=[False, True])
```

## Lỗi thường gặp

- Tính P(X = target) thay vì P(X ≥ target)
- Lệch một: tính P(X > target) (cộng i ≤ target)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
