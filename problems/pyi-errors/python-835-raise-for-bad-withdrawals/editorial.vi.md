## Hướng làm

1. Định nghĩa `class InsufficientBalance(Exception): pass`.
2. Kiểm các quy tắc theo thứ tự và `raise` đúng exception.
3. Chỉ trả về số dư mới khi mọi thứ hợp lệ.

## Lời giải mẫu

```python
class InsufficientBalance(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise InsufficientBalance(f"balance {balance} < {amount}")
    return balance - amount
```

## Lỗi thường gặp

- raise ValueError cho cả trường hợp không đủ số dư
- cho phép amount = 0 (dùng < 0)

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_withdrawals` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
