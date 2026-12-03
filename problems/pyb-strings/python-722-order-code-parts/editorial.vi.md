## Hướng làm

1. `c.split('-')` trả về ba phần.
2. Gán ra ba biến (unpacking).
3. Chuyển số đơn bằng `int()`.

## Lời giải mẫu

```python
def code_parts(codes):
    result = []
    for c in codes:
        city, number, warehouse = c.split("-")
        result.append((city, int(number), warehouse))
    return result
```

## Lỗi thường gặp

- giữ số đơn dạng chữ '00123'
- cắt độ dài cố định cho thành phố (c[:2]): sai với thành phố 3 chữ như 'HCM'

## Tự làm lại

Đóng tab này, tự viết lại hàm `code_parts` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
