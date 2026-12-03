## Hướng làm

1. Trong f-string, `{a:,}` thêm dấu phân cách.
2. Thêm ` đ` sau số.

## Lời giải mẫu

```python
def format_vnd(amounts):
    return [f"{a:,} đ" for a in amounts]
```

## Lỗi thường gặp

- quên dấu phân cách hàng nghìn: '1250000 đ'
- dùng {a:,.2f}: hiện '.00' mà hóa đơn không có

## Tự làm lại

Đóng tab này, tự viết lại hàm `format_vnd` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
