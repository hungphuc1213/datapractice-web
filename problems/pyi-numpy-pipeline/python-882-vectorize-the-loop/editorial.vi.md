## Hướng làm

1. Phép tính trên mảng áp dụng cho mọi phần tử.
2. `np.round(arr, 1)` làm tròn mọi phần tử.

## Lời giải mẫu

```python
import numpy as np


def to_fahrenheit(temps):
    return np.round(temps * 9 / 5 + 32, 1).tolist()
```

## Lỗi thường gặp

- dùng × 5 / 9 (phép đổi ngược)

## Tự làm lại

Đóng tab này, tự viết lại hàm `to_fahrenheit` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
