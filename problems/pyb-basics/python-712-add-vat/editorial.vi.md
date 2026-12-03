## Hướng làm

1. Nhân với 1.08 (100% hóa đơn + 8% thuế).
2. Làm tròn kết quả bằng `round(x)`.

## Lời giải mẫu

```python
def add_vat(amount):
    with_vat = amount * 1.08
    return round(with_vat)
```

## Lỗi thường gặp

- quên làm tròn: trả về 37800.54 thay vì 37801
- chỉ trả về tiền thuế (amount × 0.08), không phải hóa đơn sau VAT

## Tự làm lại

Đóng tab này, tự viết lại hàm `add_vat` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
