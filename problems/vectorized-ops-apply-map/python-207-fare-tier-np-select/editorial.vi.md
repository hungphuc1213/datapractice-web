## Hướng làm

1. Thay 0 hành khách bằng NaN trước khi chia để trung bình là NaN thay vì inf.
2. `np.select(danh_sách_điều_kiện, danh_sách_giá_trị, default)` trả về giá trị của điều kiện True **đầu tiên**, theo từng dòng: sắp thứ tự điều kiện cẩn thận.
3. Chỉ làm tròn `avg_fare` để hiển thị; so sánh bằng giá trị chưa làm tròn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights):
    pax = flights["passengers"].replace(0, np.nan)
    avg = flights["revenue_usd"] / pax
    conditions = [flights["passengers"] == 0, avg < 80, avg <= 150]
    out = flights[["flight_id", "passengers"]].copy()
    out["avg_fare"] = avg.round(2)
    out["fare_tier"] = np.select(conditions, ["No passengers", "Budget", "Standard"], default="Premium")
    return out
```

## Lỗi thường gặp

- Thiếu quy tắc 'No passengers' → chuyến bị hủy rơi vào mặc định 'Premium'
- Kiểm tra <= 150 trước < 80 → không chuyến nào được gắn Budget

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
