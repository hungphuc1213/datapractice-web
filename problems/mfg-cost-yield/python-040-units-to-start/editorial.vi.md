## Hướng làm

1. `groupby(…).prod()` nhân các yield.
2. `np.ceil` làm tròn lên: không có nửa khung xe.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(steps, orders):
    s = steps.sort_values(["product", "step_no"]).copy()
    s["y"] = s["good"] / s["started"]
    total = s.groupby("product")["y"].prod()
    worst = s.loc[s.groupby("product")["y"].idxmin()].set_index("product")["step"]
    o = orders.set_index("product")
    o["total_yield_pct"] = (total * 100).round(2)
    o["units_to_start"] = np.ceil((o["units_needed"] / total).round(6)).astype(int)
    o["expected_scrap"] = o["units_to_start"] - o["units_needed"]
    o["weakest_step"] = worst
    return o.reset_index().sort_values("product")
```

## Lỗi thường gặp

- Cộng thêm tỷ lệ phế phẩm thay vì chia cho yield: thiếu sản phẩm
- Lấy trung bình yield thay vì nhân

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
