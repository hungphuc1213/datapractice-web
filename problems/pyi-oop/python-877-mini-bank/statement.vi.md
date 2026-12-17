# Mô phỏng ngân hàng thu nhỏ

> Chủ đề: **Class & đối tượng** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Viết class `Bank` quản lý tài khoản và chuyển khoản, đồng thời từ chối giao dịch không hợp lệ.

## Hàm cần viết

```python
class Bank:
    def open(self, name, amount): ...
    def deposit(self, name, amount): ...
    def transfer(self, a, b, amount): ...
    def balances(self): ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_bank(ops)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`ops`**: list các dict, mỗi dòng một dict:
    - `op` (str): 'open', 'deposit' hoặc 'transfer'
    - `a` (str): tài khoản (người gửi)
    - `b` (str): người nhận (chỉ khi chuyển khoản)
    - `amount` (int): số tiền

## Yêu cầu

- `open(name, amount)` tạo tài khoản với số dư đó.
- `deposit(name, amount)` nạp thêm tiền.
- `transfer(a, b, amount)` chuyển tiền và trả về `'ok'`; trả về `'unknown_account'` nếu a hoặc b không tồn tại, `'insufficient'` nếu số dư của a không đủ (khi đó không có gì thay đổi).
- `balances()` trả về `{tên: số_dư}` sắp theo tên.
- Bài chấm ghi kết quả từng thao tác (`'ok'` cho open / deposit) và cuối cùng là `balances()`.

## Giá trị trả về

Kết quả bài chấm: `{'results': [...], 'balances': {...}}`.

## Ví dụ (Test case 1)

```python
ops = [{'op': 'open', 'a': 'An', 'b': None, 'amount': 1000000},
 {'op': 'open', 'a': 'Binh', 'b': None, 'amount': 1800000},
 {'op': 'open', 'a': 'Chi', 'b': None, 'amount': 2700000},
 {'op': 'transfer', 'a': 'Chi', 'b': 'Binh', 'amount': 1300000}, ...]  # 4 trên tổng 13

>>> run_bank(ops)
{'results': ['ok',
             'ok',
             'ok',
             'ok',
             'ok',
             'ok',
             'ok',
             'ok',
             'insufficient',
             'ok',
             'ok',
             'ok',
             'unknown_account'],
 'balances': {'An': 300000, 'Binh': 3500000, 'Chi': 3200000}}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
