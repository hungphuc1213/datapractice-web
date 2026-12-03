## Hướng làm

1. `Series.isin([...])` trả về True khi giá trị nằm trong danh sách: gọn hơn nhiều phép `==` nối bằng `|`.
2. Kết hợp với điều kiện cỡ bằng `&` (trong ngoặc).
3. Lọc và chọn bốn cột bằng `.loc`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    mask = menu_items["category"].isin(["Tea", "Cold Brew"]) & (menu_items["size"] == "Large")
    return menu_items.loc[mask, ["item_id", "item_name", "category", "price"]]
```

## Lỗi thường gặp

- Chỉ giữ Tea, quên Cold Brew
- Quên lọc cỡ

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
