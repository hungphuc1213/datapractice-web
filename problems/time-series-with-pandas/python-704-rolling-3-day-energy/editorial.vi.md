## Hướng làm

1. Dựng chuỗi ngày đầy đủ bằng `resample("D").sum()` trước: cửa sổ rolling đếm theo **dòng**, nên ngày bị thiếu sẽ kéo giãn cửa sổ.
2. `rolling(3).mean()` lấy trung bình mỗi giá trị với 2 giá trị trước; 2 kết quả đầu là NaN vì cửa sổ chưa đủ.
3. Làm tròn và định dạng.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(charging_sessions):
    daily = (charging_sessions.set_index("start_time")["energy_kwh"].resample("D").sum())

    out = pd.DataFrame({"energy_kwh": daily.round(2), "rolling_3d": daily.rolling(3).mean().round(2)}).reset_index()
    out["date"] = out["start_time"].dt.strftime("%Y-%m-%d")
    return out[["date", "energy_kwh", "rolling_3d"]]
```

## Lỗi thường gặp

- groupby bỏ qua ngày trống → cửa sổ trải dài hơn 3 ngày lịch
- min_periods=1 → 2 ngày đầu có trung bình một phần thay vì NaN

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
