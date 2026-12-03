## Hướng làm

1. `__repr__` phải trả về chuỗi.
2. `{x!r}` chèn `repr(x)` (thêm dấu nháy cho chuỗi); `{x:,}` thêm dấu phân cách.

## Lời giải mẫu

```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def __repr__(self):
        return f"Account(owner={self.owner!r}, balance={self.balance:,})"
```

## Lỗi thường gặp

- owner không có dấu nháy: Account(owner=An, ...)
- balance không có dấu phân cách

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_repr` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
