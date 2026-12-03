## Hướng làm

1. Sắp theo `order_id` và giữ Series `amount`.
2. Lặp qua ba cỡ mẫu; `head(n)` lấy n đơn đầu.
3. Độ rộng = 2 × 1.96 × sd / √n: giảm theo √n, nên dữ liệu gấp 4 lần thì độ rộng giảm một nửa.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    a = orders.sort_values("order_id")["amount"]
    rows = []
    for n in [25, 100, len(a)]:
        s = a.head(n)
        rows.append({"sample_size": n, "mean": s.mean(), "ci_width": 2 * 1.96 * s.std() / np.sqrt(n)})
    return pd.DataFrame(rows).round(2)
```

## Lỗi thường gặp

- Lấy các dòng đầu theo thứ tự trong bảng thay vì các đơn đầu theo `order_id`
- Báo cáo biên sai số (1.96 × se) làm độ rộng -> quên rằng khoảng tin cậy trải ra cả hai phía của mean

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
