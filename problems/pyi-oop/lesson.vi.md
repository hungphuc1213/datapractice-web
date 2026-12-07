# Class & đối tượng

DataFrame của pandas, giá trị datetime hay Counter đều là đối tượng: dữ liệu cộng với các phương thức làm việc trên dữ liệu đó. Tự viết vài class nhỏ giúp bạn đọc code thư viện dễ hơn và mô hình hóa các thực thể kinh doanh như tài khoản, giỏ hàng hay ngân hàng.

## 1. Class và các đối tượng của nó

![Class và các đối tượng](/lessons/pyi-oop/class-objects.svg)

```python
class Account:
    def __init__(self, owner, balance=0):   # chạy khi tạo đối tượng
        self.owner = owner                  # thuộc tính: dữ liệu lưu trên đối tượng
        self.balance = balance

    def deposit(self, amount):              # phương thức: hàm làm việc trên self
        self.balance += amount

acc = Account("An", 1_000_000)
acc.deposit(500_000)
acc.balance                                 # 1500000
```

`self` là đối tượng mà phương thức được gọi trên đó. `acc.deposit(500_000)` chính là `Account.deposit(acc, 500_000)`.

## 2. Phương thức bảo vệ quy tắc

```python
def withdraw(self, amount):
    if amount > self.balance:
        return False          # từ chối, số dư giữ nguyên
    self.balance -= amount
    return True
```

Nơi gọi dùng phương thức thay vì sửa trực tiếp `balance`, nên quy tắc chỉ nằm ở một chỗ.

## 3. __repr__ dễ đọc

```python
def __repr__(self):
    return f"Account(owner={self.owner!r}, balance={self.balance:,})"
```

`repr()` và kết quả hiển thị trong notebook dùng hàm này thay vì `<__main__.Account object at 0x...>`. `!r` thêm dấu nháy quanh chuỗi.

## 4. Thuộc tính đối tượng và thuộc tính class

```python
class Account:
    history = []                  # thuộc tính class: MỘT list dùng chung cho mọi tài khoản (lỗi)

    def __init__(self, owner):
        self.history = []         # thuộc tính đối tượng: mỗi tài khoản một list (đúng)
```

Giá trị khả biến (list, dict) nên đặt trong `__init__`.

## 5. Kế thừa

![Kế thừa giữa các class](/lessons/pyi-oop/inheritance.svg)

```python
class SavingsAccount(Account):
    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)    # chạy phần khởi tạo của class cha trước
        self.withdrawals = 0

    def withdraw(self, amount):             # chỉ ghi đè phần thay đổi
        ...
```

`SavingsAccount` là một `Account`: nó kế thừa `deposit` và `balance`.

## 6. dataclass

Với class chủ yếu chứa dữ liệu, `@dataclass` tự viết `__init__`, `__repr__` và `__eq__`:

```python
from dataclasses import dataclass, field

@dataclass(order=True)
class Transaction:
    sort_key: tuple = field(init=False, repr=False)
    txn_id: str = field(compare=False)
    date: str = field(compare=False)
    amount: int = field(compare=False)

    def __post_init__(self):
        self.sort_key = (self.date, -self.amount)
```

`order=True` so sánh các trường theo thứ tự khai báo, nên `sort_key` tính sẵn đặt đầu tiên sẽ quyết định cách sắp xếp.

## 7. Giữ trạng thái nhất quán

Trong phương thức thay đổi nhiều thứ (chuyển khoản), hãy kiểm tra mọi điều kiện trước rồi mới đổi số dư. Chuyển khoản làm dở còn tệ hơn chuyển khoản bị từ chối.

## Ghi nhớ

- `__init__` gán thuộc tính trên `self`; phương thức đọc và thay đổi chúng.
- Đặt quy tắc nghiệp vụ trong phương thức; thêm `__repr__` để hiển thị dễ đọc.
- Thuộc tính khả biến đặt trong `__init__`, không đặt trong thân class.
- Kế thừa bằng `class Con(Cha)` và `super().__init__`; dùng `@dataclass` cho class chứa dữ liệu.
