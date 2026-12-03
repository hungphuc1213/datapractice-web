## Hướng làm

1. Các hàm chuỗi nằm trong `.str`: `menu_items["item_name"].str.lower()` viết thường mọi tên.
2. `.str.contains("latte")` cho ra Series boolean; `~` đảo ngược mask (phủ định).
3. Lọc bằng mask nhưng trả về giá trị `item_name` gốc.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    name = menu_items["item_name"].str.lower()
    m = name.str.contains("latte") & ~name.str.contains("decaf")
    return menu_items.loc[m, ["item_id", "item_name", "category", "price"]]
```

## Lỗi thường gặp

- contains phân biệt hoa thường → sót 'LATTE' và 'latte'
- Quên loại đồ uống decaf
- Trả về tên đã viết thường thay vì tên gốc

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
