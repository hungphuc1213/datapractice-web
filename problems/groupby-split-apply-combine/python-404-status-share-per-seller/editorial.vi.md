## Hướng làm

1. `groupby("seller_id")["status"].value_counts(normalize=True)` cho tỉ trọng trong từng người bán (một Series có index hai cấp).
2. `unstack(fill_value=0)` biến các trạng thái thành cột và đặt 0 ở chỗ người bán không có.
3. Cố định thứ tự cột bằng `reindex(columns=...)`, nhân 100, làm tròn và đổi tên.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(orders):
    share = orders.groupby("seller_id")["status"].value_counts(normalize=True).unstack(fill_value=0) * 100
    share = share.reindex(columns=["delivered", "cancelled", "returned"], fill_value=0).round(1)
    share.columns = [f"{c}_pct" for c in share.columns]
    return share.reset_index()
```

## Lỗi thường gặp

- value_counts không có normalize → ra số đếm thay vì phần trăm
- Chia cho tổng đơn của cả sàn thay vì đơn của chính người bán
- Không có fill_value → trạng thái chưa từng có là NaN thay vì 0

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
