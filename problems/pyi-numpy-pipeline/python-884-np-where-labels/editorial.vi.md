## Hướng làm

1. `np.where(đk, a, b)` lấy a ở chỗ đk đúng, ngược lại lấy b.
2. Lồng chúng bắt đầu từ nhãn nghiêm trọng nhất.

## Lời giải mẫu

```python
import numpy as np


def temp_labels(temps):
    alert = (temps < 0) | (temps > 10)
    warning = (temps < 2) | (temps > 8)
    return np.where(alert, "alert", np.where(warning, "warning", "ok")).tolist()
```

## Lỗi thường gặp

- kiểm warning trước alert: các alert bị gắn nhãn warning

## Tự làm lại

Đóng tab này, tự viết lại hàm `temp_labels` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
