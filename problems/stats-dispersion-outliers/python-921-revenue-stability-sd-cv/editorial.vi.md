## Hướng làm

1. Nhóm theo store và tổng hợp `revenue` bằng `mean` và `std` (`std` của pandas chia cho n − 1).
2. CV = sd / mean × 100 đưa các cửa hàng quy mô khác nhau về cùng một thang đo.
3. Làm tròn và sắp `cv_pct` tăng dần.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(daily_revenue):
    g = daily_revenue.groupby("store", as_index=False)["revenue"].agg(mean_revenue="mean", sd_revenue="std")
    g["cv_pct"] = g["sd_revenue"] / g["mean_revenue"] * 100
    return g.round(2).sort_values("cv_pct")
```

## Lỗi thường gặp

- Dùng độ lệch chuẩn tổng thể (ddof=0, như `np.std`) thay vì độ lệch chuẩn mẫu
- Xếp độ ổn định theo độ lệch chuẩn thay vì CV -> cửa hàng lớn luôn trông kém ổn định

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
