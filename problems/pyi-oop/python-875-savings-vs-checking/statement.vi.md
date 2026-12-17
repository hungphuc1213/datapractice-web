# Tài khoản tiết kiệm và thanh toán (kế thừa)

> Chủ đề: **Class & đối tượng** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Dùng kế thừa: `SavingsAccount` là một `Account` nhưng rút tiền chặt chẽ hơn.

## Hàm cần viết

```python
class SavingsAccount(Account):
    def __init__(self, owner, balance=0): ...
    def withdraw(self, amount): ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_two_accounts(ops)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`ops`**: list các dict, mỗi dòng một dict:
    - `account` (str): 'savings' hoặc 'checking'
    - `op` (str): 'deposit' hoặc 'withdraw'
    - `amount` (int): số tiền (VND)

## Yêu cầu

- `Account` (có sẵn trong code mẫu) từ chối rút số tiền lớn hơn số dư.
- `SavingsAccount(Account)` ghi đè `withdraw`: tối đa 2 lần rút thành công, mỗi lần mất phí 10.000 đ (số tiền + phí phải nằm trong số dư). Lần rút bị từ chối trả về False.
- Cả hai bắt đầu với 2.000.000 đ. Bài chấm ghi hai số dư sau mỗi thao tác.

## Giá trị trả về

Kết quả bài chấm: list các tuple `(tiết_kiệm, thanh_toán)`.

## Ví dụ (Test case 1)

```python
ops = [{'account': 'savings', 'op': 'withdraw', 'amount': 600000},
 {'account': 'savings', 'op': 'withdraw', 'amount': 1800000},
 {'account': 'checking', 'op': 'withdraw', 'amount': 1600000},
 {'account': 'savings', 'op': 'withdraw', 'amount': 500000}, ...]  # 4 trên tổng 9

>>> run_two_accounts(ops)
[(1390000, 2000000),
 (1390000, 2000000),
 (1390000, 400000),
 (880000, 400000),
 (880000, 400000),
 (880000, 400000),
 (880000, 400000),
 (1980000, 400000),
 (1980000, 2200000)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
