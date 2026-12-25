## Hướng làm

1. Pivot về mỗi thiết bị một dòng.
2. So từng thiết bị với tỷ lệ tổng ở kỳ trước.
3. Kiểm tra hai cột cộng lại bằng thay đổi của tổng.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(visits):
    p = visits.pivot(index="device", columns="period", values=["visits", "orders"])
    v0, v1 = p["visits"]["before"], p["visits"]["after"]
    c0, c1 = p["orders"]["before"] / v0, p["orders"]["after"] / v1
    s0, s1 = v0 / v0.sum(), v1 / v1.sum()
    total0 = (s0 * c0).sum()
    out = pd.DataFrame({"cvr_before_pct": c0 * 100, "cvr_after_pct": c1 * 100, "mix_effect": (s1 - s0) * (c0 - total0) * 100, "rate_effect": s1 * (c1 - c0) * 100})
    return out.astype(float).round(3).reset_index().sort_values("device")
```

## Lỗi thường gặp

- Nhân thay đổi tỷ lệ với tỷ trọng cũ nên hai phần không cộng lại đủ
- Nhân cơ cấu với CVR thường: thiết bị nào tăng cũng trông như có lợi

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
