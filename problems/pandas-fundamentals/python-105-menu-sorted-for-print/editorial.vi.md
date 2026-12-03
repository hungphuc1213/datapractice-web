## Hướng làm

1. `sort_values` nhận một list cột và một list chiều sắp xếp: `ascending=[True, False, True]`.
2. Cột phân định `item_id` giúp thứ tự là duy nhất khi hai món cùng giá.
3. Chọn các cột kết quả sau khi sắp xếp (thứ tự dòng được giữ nguyên).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    out = menu_items.sort_values(["category", "price", "item_id"], ascending=[True, False, True])
    return out[["item_id", "category", "item_name", "price"]]
```

## Lỗi thường gặp

- Sắp giá tăng dần (rẻ nhất trước)
- Phân định giá bằng nhau theo item_id giảm dần
- Chỉ sắp theo giá, bỏ qua nhóm món

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
