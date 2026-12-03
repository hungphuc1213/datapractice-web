## Hướng làm

1. Nhân mỗi k với xác suất của nó rồi cộng lại: đó là giá trị trung bình dài hạn.
2. Var(X) = E[X²] − E[X]².

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(order_dist):
    d = order_dist.assign(x_p=order_dist["orders"] * order_dist["prob"],
                          x2_p=order_dist["orders"] ** 2 * order_dist["prob"])
    g = d.groupby("store")
    out = pd.DataFrame({"expected_orders": g["x_p"].sum()})
    out["variance"] = g["x2_p"].sum() - out["expected_orders"] ** 2
    out["sd"] = np.sqrt(out["variance"])
    return out.round(3).reset_index().sort_values("store")
```

## Lỗi thường gặp

- Lấy trung bình các giá trị k mà không nhân trọng số xác suất
- Báo cáo E[X²] làm phương sai (quên trừ E[X]²)

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
