# Sửa lỗi lịch sử giao dịch dùng chung

> Chủ đề: **Class & đối tượng** · Độ khó: **trung bình** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Mỗi tài khoản phải giữ lịch sử giao dịch riêng, nhưng tài khoản B lại hiện cả tiền gửi của tài khoản A.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
class Account:
    def __init__(self, owner): ...
    def deposit(self, amount): ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_history(deposits)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`deposits`**: list các dict, mỗi dòng một dict:
    - `account` (str): 'A' hoặc 'B'
    - `amount` (int): tiền gửi (VND)

## Yêu cầu

- `deposit(amount)` cộng vào số dư và thêm số tiền vào `self.history`.
- Sửa chỗ tạo `history`.
- Bài chấm trả về `(len(A.history), len(B.history), A.balance, B.balance)`.

## Giá trị trả về

Kết quả bài chấm: một tuple.

## Ví dụ (Test case 1)

```python
deposits = [{'account': 'B', 'amount': 1700000},
 {'account': 'B', 'amount': 1700000},
 {'account': 'A', 'amount': 500000},
 {'account': 'A', 'amount': 1100000}, ...]  # 4 trên tổng 6

>>> run_history(deposits)
(3, 3, 2600000, 4000000)
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
