## Hướng làm

1. Mọi phép tính có NaN đều ra NaN.
2. Các hàm `np.nan...` bỏ qua NaN; `np.isnan` tìm ra chúng.

## Lời giải mẫu

```python
import numpy as np


def nan_summary(temps):
    return {"missing": int(np.isnan(temps).sum()), "mean": round(float(np.nanmean(temps)), 2), "max": float(np.nanmax(temps))}
```

## Lỗi thường gặp

- thay NaN bằng 0 trước khi tính trung bình (kéo trung bình xuống)

## Tự làm lại

Đóng tab này, tự viết lại hàm `nan_summary` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
