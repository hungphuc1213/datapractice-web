## Hướng làm

1. Mảng có sẵn phương thức cho các thống kê thông dụng.
2. Chuyển số NumPy bằng `float()` / `int()` để kết quả gọn.

## Lời giải mẫu

```python
def temp_stats(temps):
    return (int(temps.size), round(float(temps.mean()), 2), float(temps.min()), float(temps.max()))
```

## Lỗi thường gặp

- dùng trung vị thay vì trung bình

## Tự làm lại

Đóng tab này, tự viết lại hàm `temp_stats` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
