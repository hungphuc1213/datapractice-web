# Biểu diễn dễ đọc với __repr__

> Chủ đề: **Class & đối tượng** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

In một Account chỉ thấy `<__main__.Account object at 0x...>`. Hãy cho nó cách biểu diễn dễ đọc.

## Hàm cần viết

```python
class Account:
    def __init__(self, owner, balance=0): ...
    def __repr__(self): ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_repr(accounts)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`accounts`**: list các dict, mỗi dòng một dict:
    - `owner` (str): chủ tài khoản
    - `balance` (int): số dư (VND)

## Yêu cầu

- Viết class `Account(owner, balance)` có `__repr__` trả về `"Account(owner='An', balance=1,250,000)"` (owner trong dấu nháy, balance có dấu phẩy).
- Bài chấm trả về `repr(Account(owner, balance))` cho từng dòng.

## Giá trị trả về

Kết quả bài chấm: list các chuỗi.

## Ví dụ (Test case 1)

```python
accounts = [{'owner': 'Chi', 'balance': 1007640000},
 {'owner': 'Dung', 'balance': 4240000},
 {'owner': 'An', 'balance': 1004530000}]

>>> run_repr(accounts)
["Account(owner='Chi', balance=1,007,640,000)",
 "Account(owner='Dung', balance=4,240,000)",
 "Account(owner='An', balance=1,004,530,000)"]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
