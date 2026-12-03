## Hướng làm

1. Tạo một Series boolean cho mỗi điều kiện: `menu_items["category"] == "Espresso"` và `menu_items["price"] < 4.50`.
2. Kết hợp bằng `&` (và). Mỗi điều kiện cần **dấu ngoặc** riêng vì `&` được tính trước `==`.
3. Dùng `.loc[mask, các_cột]` để lọc dòng và chọn cột trong một bước.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    mask = (menu_items["category"] == "Espresso") & (menu_items["price"] < 4.50)
    return menu_items.loc[mask, ["item_id", "item_name", "size", "price"]]
```

## Lỗi thường gặp

- Dùng | thay cho & → món rẻ của mọi nhóm lọt vào
- Dùng <= 4.50 → món giá đúng 4.50 bị lấy
- Quên điều kiện nhóm món

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
