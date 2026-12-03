## Hướng làm

1. Hàm trả giá trị lại bằng `return`.
2. `print` chỉ hiển thị; nơi gọi nhận về `None`.

## Lời giải mẫu

```python
def commission(amount):
    return round(amount * 0.05)


def commissions(sales):
    return [commission(s) for s in sales]
```

## Lỗi thường gặp

- commission() in ra giá trị thay vì return: mọi phần tử thành None

## Tự làm lại

Đóng tab này, tự viết lại hàm `commissions` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
