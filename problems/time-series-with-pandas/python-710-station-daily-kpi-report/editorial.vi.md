## Hướng làm

1. Dựng lưới trạm × ngày bằng `date_range` + `MultiIndex.from_product` + `reindex(fill_value=0)` để mọi cửa sổ đúng 7 ngày lịch.
2. Tính tổng trượt **theo từng trạm** bằng `groupby(...).transform(lambda s: s.rolling(7, min_periods=1).sum())`.
3. `groupby(...)["energy_kwh"].idxmax()` cho nhãn dòng của ngày tốt nhất mỗi trạm; đánh dấu các dòng đó, trừ trạm có giá trị lớn nhất bằng 0.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions, stations):
    day = charging_sessions["start_time"].dt.normalize()
    energy = charging_sessions.groupby([charging_sessions["station_id"], day])["energy_kwh"].sum()
    days = pd.date_range(day.min(), day.max(), freq="D")
    grid = pd.MultiIndex.from_product([stations["station_id"].sort_values(), days], names=["station_id", "day"])
    d = energy.reindex(grid, fill_value=0).rename("energy_kwh").reset_index()
    d["rolling_7d"] = d.groupby("station_id")["energy_kwh"].transform(lambda s: s.rolling(7, min_periods=1).sum())
    best = d.groupby("station_id")["energy_kwh"].idxmax()
    d["is_best_day"] = d.index.isin(best.values) & (d.groupby("station_id")["energy_kwh"].transform("max") > 0)
    d["energy_kwh"] = d["energy_kwh"].round(2)
    d["rolling_7d"] = d["rolling_7d"].round(2)
    d["date"] = d["day"].dt.strftime("%Y-%m-%d")
    return d[["station_id", "date", "energy_kwh", "rolling_7d", "is_best_day"]]
```

## Lỗi thường gặp

- Cửa sổ rolling không groupby → những ngày đầu của một trạm lẫn các ngày cuối của trạm trước
- Không dựng lưới đầy đủ → thiếu ngày và cửa sổ 7 dòng trải dài hơn 7 ngày

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
