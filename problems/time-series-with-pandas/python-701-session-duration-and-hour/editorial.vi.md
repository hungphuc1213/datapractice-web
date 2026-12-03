## Hướng làm

1. Trừ hai cột datetime cho ra một cột Timedelta; `.dt.total_seconds() // 60` chuyển nó thành số phút nguyên, kể cả khi qua nửa đêm.
2. `.dt.hour` và `.dt.day_name()` lấy các thành phần của datetime.
3. Ép số phút sang int.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    out = charging_sessions[["session_id"]].copy()
    out["duration_min"] = ((charging_sessions["end_time"] - charging_sessions["start_time"]).dt.total_seconds() // 60).astype(int)
    out["start_hour"] = charging_sessions["start_time"].dt.hour
    out["weekday"] = charging_sessions["start_time"].dt.day_name()
    return out
```

## Lỗi thường gặp

- Trừ trường phút → bỏ qua giờ và ngày
- Chỉ so giờ đồng hồ → phiên qua nửa đêm có thời lượng âm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
