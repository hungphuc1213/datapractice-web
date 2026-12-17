# Tạo class Account

> Chủ đề: **Class & đối tượng** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

Hoàn thành class `Account`: lưu số dư, gửi tiền thì tăng, rút tiền thì giảm.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
class Account:
    def __init__(self, owner, balance=0): ...
    def deposit(self, amount): ...
    def withdraw(self, amount): ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_ops(ops)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`ops`**: list các dict, mỗi dòng một dict:
    - `op` (str): 'deposit' hoặc 'withdraw'
    - `amount` (int): số tiền (VND)

## Yêu cầu

- `Account(owner, balance=0)` lưu hai giá trị thành thuộc tính.
- `deposit(amount)` cộng vào số dư.
- `withdraw(amount)` từ chối (trả về False, số dư giữ nguyên) khi số tiền lớn hơn số dư; ngược lại trừ đi và trả về True.
- Bài chấm chạy lần lượt các thao tác trên một tài khoản và ghi số dư sau mỗi thao tác.

## Giá trị trả về

Kết quả bài chấm: list số dư.

## Ví dụ (Test case 1)

```python
ops = [{'op': 'deposit', 'amount': 2200000},
 {'op': 'withdraw', 'amount': 2000000},
 {'op': 'deposit', 'amount': 300000},
 {'op': 'deposit', 'amount': 1300000}, ...]  # 4 trên tổng 6

>>> run_ops(ops)
[2200000, 200000, 500000, 1800000, 2100000, 2100000]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
