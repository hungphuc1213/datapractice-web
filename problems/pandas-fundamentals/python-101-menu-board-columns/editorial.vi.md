## Hướng làm

1. Chọn nhiều cột bằng một **list** trong ngoặc vuông: `menu_items[["item_name", "category", "price"]]` (hai lớp ngoặc = một DataFrame).
2. Đổi tên bằng `rename(columns={cũ: mới})`; hàm trả về DataFrame mới.
3. Thứ tự trong list quyết định thứ tự các cột kết quả.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    result = menu_items[["item_name", "category", "price"]]
    return result.rename(columns={"item_name": "name", "category": "section", "price": "price_usd"})
```

## Lỗi thường gặp

- Chọn đúng cột nhưng quên đổi tên
- Các cột sai thứ tự
- Trả về mọi cột thay vì ba cột được yêu cầu

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
