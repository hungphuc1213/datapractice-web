## Hướng làm

1. Với m kiểm định ở α = 0.05, dự kiến có khoảng 0.05 · m dương tính giả.
2. Bonferroni kiểm định từng cái ở mức α / m: chặt nhưng đơn giản.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(tests):
    m = len(tests)
    out = tests.copy()
    out["significant_raw"] = np.where(out["p_value"] < 0.05, "yes", "no")
    out["significant_bonferroni"] = np.where(out["p_value"] < 0.05 / m, "yes", "no")
    return out.sort_values("p_value")
```

## Lỗi thường gặp

- Nhân alpha với m thay vì chia
- Chia cho số kiểm định có ý nghĩa thô thay vì tổng số kiểm định

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
