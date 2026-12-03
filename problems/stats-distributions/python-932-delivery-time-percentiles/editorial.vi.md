## Hướng làm

1. Nhóm theo city và chọn cột `minutes`.
2. `size()` đếm số đơn; `quantile(0.5)`, `quantile(0.9)`, `quantile(0.99)` cho percentile của từng thành phố.
3. Làm tròn các cột percentile 1 chữ số và sắp theo city.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    g = deliveries.groupby("city")["minutes"]
    out = pd.DataFrame(
        {
            "orders": g.size(),
            "p50": g.quantile(0.5),
            "p90": g.quantile(0.9),
            "p99": g.quantile(0.99),
        }
    ).reset_index()
    out[["p50", "p90", "p99"]] = out[["p50", "p90", "p99"]].round(1)
    return out.sort_values("city")
```

## Lỗi thường gặp

- Dùng `interpolation='lower'` (lấy hạng gần nhất bên dưới) thay vì nội suy tuyến tính mặc định
- Tính percentile trên toàn bộ đơn rồi lặp lại cho mọi thành phố

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
