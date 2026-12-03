## Hướng làm

1. `class SavingsAccount(Account):` kế thừa mọi thứ; chỉ định nghĩa phần thay đổi.
2. `super().__init__(...)` chạy hàm khởi tạo của class cha trước.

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


class SavingsAccount(Account):
    FEE = 10_000
    MAX_WITHDRAWALS = 2

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.withdrawals = 0

    def withdraw(self, amount):
        if self.withdrawals >= self.MAX_WITHDRAWALS or amount + self.FEE > self.balance:
            return False
        self.balance -= amount + self.FEE
        self.withdrawals += 1
        return True
```

## Lỗi thường gặp

- quên tính phí
- tính cả lần rút bị từ chối vào giới hạn

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_two_accounts` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
