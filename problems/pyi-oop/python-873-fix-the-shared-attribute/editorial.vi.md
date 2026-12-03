## Hướng làm

1. Thuộc tính gán trong `__init__` bằng `self.` thuộc về một đối tượng.
2. Giá trị khả biến khai báo trong thân class được mọi đối tượng dùng chung.

## Lời giải mẫu

```python
class Account:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        self.balance += amount
        self.history.append(amount)
```

## Lỗi thường gặp

- `history = []` ở cấp class được dùng chung cho mọi tài khoản

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_history` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
