## Hướng làm

1. Sắp theo xe và thời gian.
2. `groupby("vehicle_id")["start_time"].shift(1)` cho thời điểm trước đó **trong cùng** xe (NaT ở phiên đầu).
3. Trừ, chuyển bằng `.dt.total_seconds() / 3600` (`.dt.days` sẽ bỏ phần giờ) và làm tròn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    d = charging_sessions.sort_values(["vehicle_id", "start_time"]).copy()
    prev = d.groupby("vehicle_id")["start_time"].shift(1)
    d["hours_since_prev"] = ((d["start_time"] - prev).dt.total_seconds() / 3600).round(1)
    return d[["session_id", "vehicle_id", "hours_since_prev"]]
```

## Lỗi thường gặp

- shift không groupby → phiên đầu của một xe dùng thời gian của xe khác
- Dùng .dt.days → bỏ mất phần giờ của khoảng cách

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
