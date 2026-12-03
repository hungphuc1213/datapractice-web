## Hướng làm

1. `d.get(khóa, mặc_định)` trả về giá trị mặc định khi khóa không có.

## Lời giải mẫu

```python
def lookup_prices(price_list, skus):
    prices = []
    for s in skus:
        prices.append(price_list.get(s, 0))
    return prices
```

## Lỗi thường gặp

- bỏ qua mã không có thay vì dùng 0

## Tự làm lại

Đóng tab này, tự viết lại hàm `lookup_prices` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
