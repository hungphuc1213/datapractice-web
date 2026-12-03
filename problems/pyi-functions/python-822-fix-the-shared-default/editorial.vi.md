## Hướng làm

1. Giá trị mặc định được tính một lần, lúc định nghĩa hàm.
2. Dùng `booked=None` và tạo list bên trong hàm.

## Lời giải mẫu

```python
def book(seat, booked=None):
    if booked is None:
        booked = []
    booked.append(seat)
    return booked
```

## Lỗi thường gặp

- `booked=[]` chỉ được tạo một lần và dùng chung cho mọi lần gọi

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_bookings` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
