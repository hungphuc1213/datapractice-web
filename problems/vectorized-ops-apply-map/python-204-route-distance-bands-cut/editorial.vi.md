## Hướng làm

1. `pd.cut(giá_trị, bins, labels)` xếp mỗi giá trị vào một khoảng.
2. Mặc định các khoảng đóng bên phải, `(800, 2000]`; `right=False` biến chúng thành `[800, 2000)` như đề yêu cầu.
3. Dùng `np.inf` làm biên cuối và chuyển kết quả categorical sang văn bản bằng `.astype(str)`.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(routes):
    out = routes[["route_code", "distance_km"]].copy()
    out["band"] = pd.cut(routes["distance_km"], bins=[0, 800, 2000, np.inf],
                         labels=["Short", "Medium", "Long"], right=False).astype(str)
    return out
```

## Lỗi thường gặp

- Mặc định right=True → đúng 800 km rơi vào Short
- Dùng qcut (nhóm bằng nhau) thay vì biên cố định

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
