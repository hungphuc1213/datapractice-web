## Hướng làm

1. Lọc các chuyến đã khai thác và sắp theo `flight_id` để các giá trị bằng nhau được phân định theo thứ tự xác định.
2. `pd.qcut(giá_trị, 4)` tạo 4 nhóm có cùng số dòng; khi có giá trị bằng nhau nó có thể lỗi hoặc chia không đều, nên xếp hạng trước bằng `rank(method='first')` (hạng duy nhất).
3. Làm tròn hệ số lấp đầy để hiển thị sau khi đã tính tứ phân vị, và chuyển nhãn sang văn bản.

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(flights):
    op = flights[flights["passengers"] > 0].sort_values("flight_id").copy()
    lf = op["passengers"] / op["seats"]
    op["quartile"] = pd.qcut(lf.rank(method="first"), 4, labels=["Q1", "Q2", "Q3", "Q4"]).astype(str)
    op["load_factor"] = lf.round(3)
    return op[["flight_id", "load_factor", "quartile"]]
```

## Lỗi thường gặp

- Giữ chuyến bị hủy → chúng chiếm Q1 và làm lệch mọi biên
- Dùng cut (khoảng bằng nhau) thay vì qcut (nhóm bằng nhau)
- Đảo nhãn → chuyến đông nhất bị gọi là Q1

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
