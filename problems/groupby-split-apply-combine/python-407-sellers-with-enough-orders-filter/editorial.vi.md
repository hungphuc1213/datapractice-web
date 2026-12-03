## Hướng làm

1. `groupby(khóa).filter(hàm)` gọi `hàm` với DataFrame của từng nhóm và giữ **mọi dòng** của các nhóm mà hàm trả về True.
2. Lọc đơn đã giao trước để ngưỡng chỉ đếm những đơn này.
3. Ở đây `hàm` là `lambda g: len(g) >= 5`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    d = orders[orders["status"] == "delivered"]
    kept = d.groupby("seller_id").filter(lambda g: len(g) >= 5)
    return kept[["order_id", "seller_id", "gross_amount"]]
```

## Lỗi thường gặp

- Đếm mọi trạng thái vào ngưỡng 5 → người bán hủy nhiều cũng đạt
- Dùng > 5 → người bán có đúng 5 đơn bị loại

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
