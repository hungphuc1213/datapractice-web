## Hướng làm

1. `axis=1` gộp theo cột (mỗi dòng một giá trị); `axis=0` gộp theo dòng (mỗi cột một giá trị).

## Lời giải mẫu

```python
import numpy as np


def warehouse_means(grid):
    return {"by_warehouse": np.round(grid.mean(axis=1), 2).tolist(), "by_hour": np.round(grid.mean(axis=0), 2).tolist()}
```

## Lỗi thường gặp

- đảo axis=0 và axis=1

## Tự làm lại

Đóng tab này, tự viết lại hàm `warehouse_means` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
