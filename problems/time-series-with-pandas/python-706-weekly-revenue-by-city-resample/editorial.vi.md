## Hướng làm

1. `dt.to_period("W-SUN")` gán mỗi thời điểm vào tuần kết thúc Chủ Nhật; `.dt.start_time` cho ra Thứ Hai của tuần đó.
2. (Tương đương: `dt.normalize() - pd.to_timedelta(dt.dayofweek, unit="D")`, Thứ Hai = 0.)
3. Nhóm theo thành phố và tuần bằng named aggregation, làm tròn và định dạng.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    d = charging_sessions.copy()
    d["city"] = d["station_id"].map(stations.set_index("station_id")["city"])
    d["week_start"] = d["start_time"].dt.to_period("W-SUN").dt.start_time
    out = d.groupby(["city", "week_start"], as_index=False).agg(sessions=("session_id", "count"), revenue=("cost_usd", "sum"))
    out["revenue"] = out["revenue"].round(2)
    out["week_start"] = out["week_start"].dt.strftime("%Y-%m-%d")
    return out.sort_values(["city", "week_start"])
```

## Lỗi thường gặp

- Tuần bắt đầu Chủ Nhật (W-SAT) thay vì Thứ Hai
- Lệch một ngày khi tính Thứ Hai → gắn nhãn Chủ Nhật trước đó

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
