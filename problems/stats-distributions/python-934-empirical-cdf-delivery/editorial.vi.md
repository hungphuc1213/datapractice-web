## Hướng làm

1. Mean của một cột boolean là tỷ lệ giá trị True.
2. CDF thực nghiệm tại x = tỷ lệ giá trị ≤ x.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"]
    out = pd.DataFrame({
        "within_30_pct": g.apply(lambda s: (s <= 30).mean() * 100).round(1),
        "within_45_pct": g.apply(lambda s: (s <= 45).mean() * 100).round(1),
        "within_60_pct": g.apply(lambda s: (s <= 60).mean() * 100).round(1),
    }).reset_index()
    return out.sort_values("city")
```

## Lỗi thường gặp

- Dùng < thay vì ≤, nên bỏ sót đơn giao đúng ngưỡng
- Trả về số lượng thay vì phần trăm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
