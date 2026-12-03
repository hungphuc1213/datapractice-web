## Hướng làm

1. `dt.normalize()` đặt giờ về nửa đêm, giữ ngày ở dạng datetime.
2. Đếm theo (trạm, ngày), rồi dựng lưới đầy đủ bằng `pd.date_range` và `pd.MultiIndex.from_product`.
3. `reindex(grid, fill_value=0)` thêm các cặp còn thiếu với giá trị 0.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    counts = charging_sessions.groupby([charging_sessions["station_id"], day]).size()
    days = pd.date_range(day.min(), day.max(), freq="D")
    grid = pd.MultiIndex.from_product([stations["station_id"].sort_values(), days], names=["station_id", "start_time"])
    out = counts.reindex(grid, fill_value=0).rename("sessions").reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["station_id", "date", "sessions"]]
```

## Lỗi thường gặp

- Không reindex → các ngày bằng 0 bị thiếu trong lưới
- Lấy trạm từ bảng phiên → trạm không có phiên bị thiếu

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
