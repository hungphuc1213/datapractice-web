## Hướng làm

1. Lọc các món thường trước và làm việc trên `.copy()` để thêm cột an toàn.
2. Tạo cột `reason` trống, rồi điền bằng `.loc[mask, "reason"] = "..."` cho mỗi quy tắc (so sánh với NaN là False, nên `calories > 400` không bao giờ đánh dấu món thiếu calo).
3. Giữ các dòng có `reason` (`notna()`), rồi sắp xếp với ba khóa và hai chiều.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    regular = menu_items[menu_items["is_seasonal"] == False].copy()
    regular["reason"] = None
    regular.loc[regular["calories"] > 400, "reason"] = "High calories"
    unknown = regular["calories"].isna() & (regular["category"] == "Bakery")
    regular.loc[unknown, "reason"] = "Unknown calories"
    out = regular[regular["reason"].notna()]
    out = out.sort_values(["reason", "price", "item_id"], ascending=[True, False, True])
    return out[["item_id", "item_name", "category", "calories", "reason"]]
```

## Lỗi thường gặp

- Quên loại món theo mùa
- calories >= 400 → món đúng 400 bị đánh dấu
- Đánh dấu thiếu calo ở mọi nhóm, không chỉ Bakery

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
