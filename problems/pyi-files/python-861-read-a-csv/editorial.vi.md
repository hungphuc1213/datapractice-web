## Hướng làm

1. `io.StringIO(text)` làm chuỗi hoạt động như một file đang mở.
2. `csv.DictReader` dùng dòng tiêu đề làm khóa.
3. Chuyển kiểu các trường số.

## Lời giải mẫu

```python
import csv
import io


def parse_orders(csv_text):
    rows = []
    for r in csv.DictReader(io.StringIO(csv_text)):
        r["qty"] = int(r["qty"])
        r["price"] = int(r["price"])
        rows.append(r)
    return rows
```

## Lỗi thường gặp

- giữ qty và price dạng chữ
- bỏ dòng dữ liệu đầu tiên (tưởng là tiêu đề)

## Tự làm lại

Đóng tab này, tự viết lại hàm `parse_orders` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
