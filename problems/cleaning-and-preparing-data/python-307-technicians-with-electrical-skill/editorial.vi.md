## Hướng làm

1. Viết một hàm tách nhỏ: tách theo biểu thức chính quy `[;,]`, `strip()` và `lower()` từng mảnh, bỏ mảnh rỗng; giá trị thiếu cho ra list rỗng.
2. `skills.str.len()` đếm số phần tử của mỗi list.
3. Kiểm tra từ chính xác bằng `"electrical" in list` (không tìm chuỗi con).

## Lời giải mẫu

```python
import numpy as np
import pandas as pd


def solve(technicians):
    import re

    def parse(text):
        if pd.isna(text):
            return []
        parts = [p.strip().lower() for p in re.split(r"[;,]", text)]
        return [p for p in parts if p]

    skills = technicians["skills"].apply(parse)
    out = technicians[["technician_id", "full_name"]].copy()
    out["skill_count"] = skills.str.len()
    return out[skills.apply(lambda s: "electrical" in s)]
```

## Lỗi thường gặp

- Tìm chuỗi con → 'electrician-helper' bị tính là electrical
- Đếm cả mảnh rỗng → dấu ';' ở cuối làm tăng số kỹ năng
- Không viết thường → sót 'Electrical' và 'ELECTRICAL'

## Tự làm lại

Đóng tab này, tự viết lại hàm `solve` trong trình soạn thảo mà không nhìn lời giải, rồi bấm **Chạy thử** trên dữ liệu mẫu và **Nộp bài**. Đọc hiểu lời giải chưa có nghĩa là tự viết được.
