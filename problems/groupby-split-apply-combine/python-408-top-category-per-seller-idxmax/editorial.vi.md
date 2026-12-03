## Hướng làm

1. Tổng hợp doanh thu theo người bán và ngành trước.
2. `groupby("seller_id")["gross_amount"].idxmax()` trả về, cho mỗi người bán, **nhãn dòng** của giá trị lớn nhất; `rev.loc[...]` lấy nguyên các dòng đó nên ngành và doanh thu đi cùng nhau.
3. `idxmax` trả về giá trị lớn nhất đầu tiên gặp: sắp theo ngành trước giúp trường hợp bằng nhau chọn ngành đứng trước theo bảng chữ cái. Sau đó map tên người bán.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders, sellers):
    d = orders[orders["status"] == "delivered"]
    rev = d.groupby(["seller_id", "category"], as_index=False)["gross_amount"].sum()
    rev = rev.sort_values(["seller_id", "category"])
    best = rev.loc[rev.groupby("seller_id")["gross_amount"].idxmax()]
    best = best.rename(columns={"category": "top_category", "gross_amount": "revenue"})
    best["revenue"] = best["revenue"].round(2)
    best["seller_name"] = best["seller_id"].map(sellers.set_index("seller_id")["seller_name"])
    return best[["seller_id", "seller_name", "top_category", "revenue"]].sort_values("seller_id")
```

## Lỗi thường gặp

- Chọn ngành có nhiều đơn nhất thay vì doanh thu cao nhất
- Lấy max của ngành và max của doanh thu riêng rẽ → ngành không khớp với doanh thu

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
