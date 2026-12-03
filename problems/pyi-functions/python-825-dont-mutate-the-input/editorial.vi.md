## Hướng làm

1. `{**b, 'total': ...}` tạo dict mới từ `b`.
2. Comprehension trả về list mới; các dict gốc giữ nguyên.

## Lời giải mẫu

```python
def with_fee(bookings):
    return [{**b, "total": (b["price"] + 5000) * b["tickets"]} for b in bookings]
```

## Lỗi thường gặp

- thêm `total` và sửa `price` ngay trong dict của nơi gọi

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_with_fee` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
