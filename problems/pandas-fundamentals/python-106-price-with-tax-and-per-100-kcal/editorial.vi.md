## Hướng làm

1. Làm việc trên một bản sao (`.copy()`) của các cột cần giữ, rồi thêm cột mới bằng `out["cột_mới"] = ...`.
2. Phép tính trên cả cột được vector hóa: `menu_items["price"] * 1.08` tính mọi dòng cùng lúc; `.round(2)` để làm tròn.
3. Thay 0 calo bằng NaN trước khi chia: `calories.where(calories > 0)` giữ giá trị ở chỗ điều kiện True và đặt NaN ở chỗ còn lại. NaN trong phép chia cho ra NaN.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items[["item_id", "item_name", "price"]].copy()
    out["price_with_tax"] = (menu_items["price"] * 1.08).round(2)
    kcal = menu_items["calories"].where(menu_items["calories"] > 0)
    out["price_per_100kcal"] = (menu_items["price"] / kcal * 100).round(2)
    return out
```

## Lỗi thường gặp

- Chia cho 0 calo → ra inf thay vì NaN
- Quên làm tròn 2 chữ số thập phân
- Cộng 0.08 thay vì nhân 1.08

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
