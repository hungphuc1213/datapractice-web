## Hướng làm

1. Nhóm một lần để lấy trung bình và độ lệch chuẩn.
2. Cp hỏi: độ dao động đủ nhỏ chưa? Cpk hỏi thêm: có đúng chỗ không?

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(measurements, spec):
    lo, hi = spec["lower_spec"].iloc[0], spec["upper_spec"].iloc[0]
    g = measurements.groupby("machine")["diameter_mm"].agg(["mean", "std"])
    cp = (hi - lo) / (6 * g["std"])
    cpk = np.minimum(hi - g["mean"], g["mean"] - lo) / (3 * g["std"])
    g["cp"], g["cpk"] = cp.round(2), cpk.round(2)
    g["advice"] = np.select([cpk >= 1.33, cp >= 1.33], ["Capable", "Centre the process"], "Reduce the variation")
    g["mean"], g["std"] = g["mean"].round(3), g["std"].round(3)
    return g.reset_index().sort_values("machine")[["machine", "mean", "std", "cp", "cpk", "advice"]]
```

## Lỗi thường gặp

- Chỉ xét giới hạn trên: máy tiện quá nhỏ trông hoàn hảo
- Kết luận bằng Cp, bỏ qua việc quy trình bị lệch tâm

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
