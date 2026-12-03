## Hướng làm

1. `assign(source="...")` trả về bản sao có thêm một cột hằng.
2. `pd.concat([a, b])` xếp chồng các DataFrame theo chiều dọc, giữ thứ tự trong list.
3. `ignore_index=True` tạo index mới 0..n-1 thay vì giữ nhãn cũ.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(watch_sessions):
    mobile = watch_sessions[watch_sessions["device"] == "Mobile"].assign(source="mobile_team")
    tv = watch_sessions[watch_sessions["device"] == "TV"].assign(source="tv_team")
    out = pd.concat([mobile, tv], ignore_index=True)
    return out[["session_id", "device", "minutes_watched", "source"]]
```

## Lỗi thường gặp

- Dùng outer merge → các dòng bị sắp lại theo các cột chung thay vì xếp chồng đúng thứ tự
- Xếp TV lên trước

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
