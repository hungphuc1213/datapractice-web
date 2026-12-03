## Hướng làm

1. Đọc bằng DictReader, gom nhóm bằng `setdefault`.
2. `json.dumps(obj, sort_keys=True)` chuyển thành chuỗi với khóa sắp A→Z.

## Lời giải mẫu

```python
import csv
import io
import json


def to_json(csv_text):
    result = {}
    for r in csv.DictReader(io.StringIO(csv_text)):
        s = result.setdefault(r["restaurant"], {"orders": 0, "revenue": 0})
        s["orders"] += 1
        s["revenue"] += int(r["qty"]) * int(r["price"])
    return json.dumps(result, sort_keys=True)
```

## Lỗi thường gặp

- trả về dict, không phải chuỗi JSON
- doanh thu chỉ cộng giá, quên số lượng

## Tự làm lại

Đóng tab này, tự viết lại hàm `to_json` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
