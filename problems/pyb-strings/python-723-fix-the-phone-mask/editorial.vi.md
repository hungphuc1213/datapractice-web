## Hướng làm

1. Chỉ số âm đếm từ cuối: `p[-3:]` là 3 ký tự cuối.
2. `'*' * n` lặp dấu sao n lần.

## Lời giải mẫu

```python
def mask_phones(phones):
    masked = []
    for p in phones:
        masked.append("*" * (len(p) - 3) + p[-3:])
    return masked
```

## Lỗi thường gặp

- p[:3] giữ 3 số đầu thay vì 3 số cuối
- luôn 3 dấu sao: số đã che ngắn hơn số gốc

## Tự làm lại

Đóng tab này, tự viết lại hàm `mask_phones` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
