## Hướng làm

1. `Series.between(17, 20)` mặc định tính cả hai đầu.
2. Cộng một cột boolean là đếm các giá trị True (`count` sẽ đếm mọi dòng).
3. Left merge vào `stations` để giữ trạm không hoạt động, điền 0, và tránh chia cho 0 với trạm không có phiên.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    d = charging_sessions.assign(is_peak=charging_sessions["start_time"].dt.hour.between(17, 20))
    agg = d.groupby("station_id").agg(sessions=("session_id", "count"), peak_sessions=("is_peak", "sum"))
    out = stations[["station_id", "city"]].merge(agg, on="station_id", how="left")
    out[["sessions", "peak_sessions"]] = out[["sessions", "peak_sessions"]].fillna(0).astype(int)
    out["peak_share_pct"] = np.where(out["sessions"] > 0, out["peak_sessions"] / out["sessions"].replace(0, 1) * 100, 0.0).round(1)
    return out.sort_values(["peak_share_pct", "station_id"], ascending=[False, True])
```

## Lỗi thường gặp

- Dùng giờ < 20 → phiên bắt đầu lúc 20:xx không được tính cao điểm
- count trên boolean đếm mọi dòng → tỉ trọng luôn là 100

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
