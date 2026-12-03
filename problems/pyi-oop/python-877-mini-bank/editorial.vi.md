## Hướng làm

1. Lưu số dư trong một dict của đối tượng.
2. Kiểm tra mọi thứ trước khi thay đổi bất cứ gì (không có chuyển khoản làm dở).

## Lời giải mẫu

```python
class Bank:
    def __init__(self):
        self.accounts = {}

    def open(self, name, amount):
        self.accounts[name] = amount
        return "ok"

    def deposit(self, name, amount):
        self.accounts[name] += amount
        return "ok"

    def transfer(self, a, b, amount):
        if a not in self.accounts or b not in self.accounts:
            return "unknown_account"
        if self.accounts[a] < amount:
            return "insufficient"
        self.accounts[a] -= amount
        self.accounts[b] += amount
        return "ok"

    def balances(self):
        return {n: self.accounts[n] for n in sorted(self.accounts)}
```

## Lỗi thường gặp

- trừ tiền của a kể cả khi b không tồn tại
- cho phép chuyển nhiều hơn số dư

## Tự làm lại

Đóng tab này, tự viết lại hàm `run_bank` mà không nhìn lời giải, bấm **Chạy thử** rồi **Nộp bài**.
