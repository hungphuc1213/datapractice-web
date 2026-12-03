## Hướng làm

1. `groupby("event_name")["user_id"].nunique()` đếm người dùng khác nhau theo sự kiện.
2. `reindex(steps)` sắp các bước theo thứ tự phễu (groupby sắp theo bảng chữ cái).
3. Chia cho giá trị đầu để có `pct_of_first` và cho `shift(1)` để có `pct_of_prev`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(events):
    steps = ["view_product", "add_to_cart", "begin_checkout", "purchase"]
    users = events.groupby("event_name")["user_id"].nunique().reindex(steps, fill_value=0)
    out = pd.DataFrame({"step": steps, "users": users.values})
    out["pct_of_first"] = (out["users"] / out["users"].iloc[0] * 100).round(1)
    out["pct_of_prev"] = (out["users"] / out["users"].shift(1) * 100).round(1)
    return out
```

## Lỗi thường gặp

- Đếm sự kiện thay vì người dùng khác nhau
- Giữ thứ tự bảng chữ cái của groupby thay vì thứ tự phễu

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
