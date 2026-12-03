## Hướng làm

1. Số bị thiếu trong pandas là `NaN`. `NaN == NaN` là False, nên đừng bao giờ so sánh `== np.nan`.
2. `Series.isna()` trả về True đúng với các giá trị bị thiếu.
3. Dùng nó làm mask cho dòng trong `.loc`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(menu_items):
    return menu_items.loc[menu_items["calories"].isna(), ["item_id", "item_name", "category"]]
```

## Lỗi thường gặp

- So sánh == np.nan → luôn False, không có dòng nào
- Coi 0 calo là thiếu
- Dùng notna() → trả về các món đã đo

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
