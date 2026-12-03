## Hướng làm

1. So sánh trên mảng cho mảng boolean.
2. Kết hợp bằng `|` (hoặc) / `&` (và), có dấu ngoặc.
3. `mask.sum()` đếm số giá trị True.

## Lời giải mẫu

```python
def out_of_range(temps):
    mask = (temps < 2) | (temps > 8)
    count = int(mask.sum())
    return (count, round(100 * count / temps.size, 1))
```

## Lỗi thường gặp

- dùng & thay vì |: không số đo nào vừa dưới 2 vừa trên 8
- dùng <= 2 / >= 8

## Tự làm lại

Đóng tab này, tự viết lại hàm `out_of_range` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
