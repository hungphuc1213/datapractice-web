## Hướng làm

1. `DataFrame.nlargest(n, cột)` trả về n dòng có giá trị lớn nhất.
2. Mặc định chỉ trả về n dòng; `keep='all'` giữ thêm mọi dòng đồng hạng với vị trí cuối.
3. Chọn ba cột kết quả.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.nlargest(3, "price", keep="all")[["item_id", "item_name", "price"]]
```

## Lỗi thường gặp

- sort_values + head(3) → các món đồng hạng bị cắt mất
- Dùng nsmallest → lấy các món rẻ nhất
- nlargest không có keep='all' → chỉ 3 dòng kể cả khi đồng hạng

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
