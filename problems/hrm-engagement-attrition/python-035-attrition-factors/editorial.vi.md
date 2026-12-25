## Hướng làm

1. Mỗi yếu tố một mặt nạ boolean; `~mask` là nhóm so sánh.
2. Trung bình của cột 0/1 là tỷ lệ.
3. Tỷ lệ cao hơn là mối liên hệ, chưa phải nguyên nhân.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(employees):
    e = employees
    factors = {"Compa-ratio below 0.85": e["compa_ratio"] < 0.85, "Manager changed twice or more": e["manager_changes"] >= 2, "No promotion for 3 years": e["years_since_promotion"] >= 3}
    rows = []
    for name, yes in factors.items():
        a, b = e.loc[yes, "left_within_12m"], e.loc[~yes, "left_within_12m"]
        rows.append((name, len(a), round(a.mean() * 100, 1), round(b.mean() * 100, 1), round(a.mean() / b.mean(), 2)))
    return pd.DataFrame(rows, columns=["factor", "employees", "rate_with_pct", "rate_without_pct", "times_higher"]).sort_values("times_higher", ascending=False)
```

## Lỗi thường gặp

- Hỏi bao nhiêu người nghỉ có yếu tố đó, thực ra chỉ cho biết nó phổ biến đến đâu
- So với toàn bộ nhân viên, vốn đã gồm chính nhóm đó

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
