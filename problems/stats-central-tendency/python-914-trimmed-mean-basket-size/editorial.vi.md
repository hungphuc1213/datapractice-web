## Hướng làm

1. Nhóm theo cửa hàng và sắp xếp giá trị của từng nhóm.
2. k = int(n × 0.1); giữ `s.iloc[k : n - k]`.
3. Trimmed mean nằm giữa mean và median: ít bị outlier ảnh hưởng nhưng vẫn dùng 80% số đơn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    rows = []
    for store, s in orders.groupby("store")["basket_k"]:
        s = s.sort_values()
        k = int(len(s) * 0.1)
        rows.append({
            "store": store,
            "mean_k": round(s.mean(), 1),
            "median_k": round(s.median(), 1),
            "trimmed_mean_k": round(s.iloc[k : len(s) - k].mean(), 1),
        })
    return pd.DataFrame(rows).sort_values("store")
```

## Lỗi thường gặp

- Chỉ bỏ các giá trị lớn nhất, không bỏ cả hai đầu
- Làm tròn k thay vì lấy phần nguyên (int)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
