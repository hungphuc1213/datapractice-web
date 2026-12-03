## Hướng làm

1. Dựng lại doanh thu từng cửa hàng: `orders × aov`.
2. AOV vùng = tổng doanh thu / tổng số đơn: mỗi đơn được tính một lần, nên cửa hàng lớn có trọng số lớn hơn.
3. Trung bình các AOV cửa hàng cho mọi cửa hàng cùng trọng số dù lớn hay nhỏ: đó là lỗi của quản lý.
4. Tính chênh lệch từ giá trị chưa làm tròn, rồi làm tròn từng cột.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(store_month):
    df = store_month.assign(revenue=store_month["orders"] * store_month["aov"])
    g = df.groupby("region")
    true_aov = g["revenue"].sum() / g["orders"].sum()
    naive = g["aov"].mean()
    out = pd.DataFrame({
        "true_aov": true_aov.round(0),
        "naive_aov": naive.round(0),
        "gap_pct": ((naive - true_aov) / true_aov * 100).round(2),
    }).reset_index()
    return out.sort_values("region")
```

## Lỗi thường gặp

- Lấy trọng số AOV theo doanh thu thay vì theo số đơn
- Chia chênh lệch cho AOV sai thay vì AOV đúng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
