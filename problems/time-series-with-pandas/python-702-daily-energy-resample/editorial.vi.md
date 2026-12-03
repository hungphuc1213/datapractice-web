## Hướng làm

1. `resample` cần DatetimeIndex: `set_index("start_time")`.
2. `resample("D").sum()` tạo mỗi ngày một nhóm, điền 0 cho ngày trống khi dùng sum.
3. Làm tròn, reset index và định dạng ngày.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    daily = (charging_sessions.set_index("start_time")["energy_kwh"].resample("D").sum())

    out = daily.round(2).reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "energy_kwh"]]
```

## Lỗi thường gặp

- groupby theo ngày → thiếu các ngày không có phiên
- Dùng end_time → phiên qua nửa đêm rơi vào ngày hôm sau

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
