# Báo lỗi khi rút tiền không hợp lệ

> Chủ đề: **Lỗi & kiểm tra dữ liệu** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

`withdraw(balance, amount)` phải từ chối yêu cầu không hợp lệ bằng cách **raise** exception, để nơi gọi tự quyết hiển thị gì.

## Hàm cần viết

```python
class InsufficientBalance(Exception):
    pass


def withdraw(balance, amount):
    ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_withdrawals(requests)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`requests`**: list các dict, mỗi dòng một dict:
    - `balance` (int): số dư ví (VND)
    - `amount` (int): số tiền muốn rút

## Yêu cầu

- amount ≤ 0 → `raise ValueError(...)`.
- amount > balance → raise class exception tự định nghĩa `InsufficientBalance` (kế thừa `Exception`).
- Ngược lại trả về số dư mới.
- Bài chấm ghi lại số dư mới hoặc tên class exception cho từng yêu cầu.

## Giá trị trả về

Kết quả bài chấm: list số dư mới hoặc tên exception.

## Ví dụ (Test case 1)

```python
requests = [{'balance': 342000, 'amount': 352000},
 {'balance': 342000, 'amount': 342000},
 {'balance': 342000, 'amount': 352000},
 {'balance': 342000, 'amount': 120000}, ...]  # 4 trên tổng 8

>>> run_withdrawals(requests)
['InsufficientBalance',
 '0',
 'InsufficientBalance',
 '222000',
 'ValueError',
 'ValueError',
 '222000',
 '222000']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
