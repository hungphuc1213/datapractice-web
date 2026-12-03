# So sánh giao dịch bằng dataclass

> Chủ đề: **Class & đối tượng** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Định nghĩa dataclass `Transaction` sắp theo ngày, rồi theo số tiền (lớn trước nếu cùng ngày).

## Hàm cần viết

```python
@dataclass(order=True)
class Transaction:
    ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_sort(txns)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`txns`**: list các dict, mỗi dòng một dict:
    - `txn_id` (str): mã giao dịch
    - `date` (str): ngày ISO
    - `amount` (int): số tiền

## Yêu cầu

- `Transaction(txn_id, date, amount)` với `@dataclass(order=True)`.
- Gợi ý: thêm trường đầu tiên `sort_key` với `field(init=False, repr=False)` gán trong `__post_init__` bằng `(date, -amount)`, và `compare=False` cho các trường còn lại.
- Bài chấm sắp các đối tượng `Transaction` và trả về mã của chúng.

## Giá trị trả về

Kết quả bài chấm: list các mã.

## Ví dụ (Test case 1)

```python
txns = [{'txn_id': 'TX569', 'date': '2026-03-08', 'amount': 310000},
 {'txn_id': 'TX836', 'date': '2026-03-08', 'amount': 110000},
 {'txn_id': 'TX282', 'date': '2026-03-05', 'amount': 270000},
 {'txn_id': 'TX366', 'date': '2026-03-02', 'amount': 250000}, ...]  # 4 trên tổng 6

>>> run_sort(txns)
['TX366', 'TX353', 'TX282', 'TX268', 'TX569', 'TX836']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
