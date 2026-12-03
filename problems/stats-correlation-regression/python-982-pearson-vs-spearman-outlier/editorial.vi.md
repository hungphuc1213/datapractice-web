## Hướng làm

1. Pearson: `stores['staff'].corr(stores['revenue'])`. Outlier kéo hệ số lệch xa quy luật chung.
2. Spearman: xếp hạng hai cột bằng `rank()` (hạng trung bình cho giá trị bằng nhau), rồi tính tương quan Pearson trên hạng. Dùng hạng giúp hạn chế ảnh hưởng của outlier.
3. Đưa cả hai vào DataFrame hai dòng và làm tròn.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(stores):
    return pd.DataFrame(
        {
            "method": ["pearson", "spearman"],
            "r": [
                round(stores["staff"].corr(stores["revenue"]), 4),
                round(stores["staff"].rank().corr(stores["revenue"].rank()), 4),
            ],
        }
    )
```

## Lỗi thường gặp

- Xếp hạng bằng `method='first'` trước khi tính Pearson -> các cửa hàng cùng số nhân viên nhận hạng khác nhau
- Xếp hạng bằng `method='dense'` -> giá trị bằng nhau không nhận hạng trung bình

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
