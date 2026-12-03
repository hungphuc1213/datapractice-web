## Hướng làm

1. `np.where(điều_kiện, a, b)` chọn `a` ở chỗ điều kiện True và `b` ở chỗ còn lại, cho cả cột cùng lúc.
2. So sánh với NaN luôn là False, nên `delay_min <= 15` sẽ đưa chuyến bị hủy vào `'Delayed'`: hãy kiểm tra `isna()` **trước**.
3. Lồng thêm một `np.where` cho hai trường hợp còn lại.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights):
    out = flights[["flight_id", "delay_min"]].copy()
    out["status"] = np.where(flights["delay_min"].isna(), "Cancelled",
                             np.where(flights["delay_min"] <= 15, "On time", "Delayed"))
    return out
```

## Lỗi thường gặp

- Không kiểm tra NaN → chuyến bị hủy bị gắn nhãn Delayed
- Dùng < 15 → trễ đúng 15 phút bị gắn Delayed

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
