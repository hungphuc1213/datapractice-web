## Hướng làm

1. Tính Q1, Q3 và IQR = Q3 − Q1 trên `minutes`, rồi hai hàng rào.
2. Tính z bằng mean và sd mẫu (`Series.std()` đã chia cho n − 1).
3. Đổi hai điều kiện thành cột 1 / 0 bằng `.astype(int)`.
4. Giữ các dòng có ít nhất một cờ bằng 1 (`|`), chọn cột và sắp xếp.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(deliveries):
    m = deliveries["minutes"]
    q1, q3 = m.quantile(0.25), m.quantile(0.75)
    iqr = q3 - q1
    z = (m - m.mean()) / m.std()
    out = deliveries.assign(
        iqr_flag=((m < q1 - 1.5 * iqr) | (m > q3 + 1.5 * iqr)).astype(int),
        z_flag=(z.abs() > 2.5).astype(int),
    )
    out = out[(out["iqr_flag"] == 1) | (out["z_flag"] == 1)]
    return out[["order_id", "minutes", "iqr_flag", "z_flag"]].sort_values("order_id")
```

## Lỗi thường gặp

- Tính z bằng sd tổng thể (ddof=0) -> các đơn sát ngưỡng bị gắn cờ nhầm
- Chỉ giữ đơn bị cả hai quy tắc gắn cờ (AND) thay vì ít nhất một quy tắc (OR)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
