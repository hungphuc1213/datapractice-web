## Hướng làm

1. `self.balance` là số dư của chính tài khoản; các phương thức đọc và thay đổi nó.
2. Kiểm tra số tiền trước khi trừ.

## Lời giải mẫu

```python
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True
```

## Lỗi thường gặp

- withdraw cho phép số dư âm

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_ops` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
