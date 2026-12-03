## Hướng làm

1. Mẫu: `[biểu_thức for phần_tử in danh_sách]`.
2. Biểu thức là `round(p * 1.1)`.

## Lời giải mẫu

```python
def with_vat(prices):
    return [round(p * 1.1) for p in prices]
```

## Lỗi thường gặp

- quên làm tròn
- chỉ trả về tiền thuế (p * 0.1)

## Tự làm lại

Đóng tab này, tự viết lại hàm `with_vat` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
