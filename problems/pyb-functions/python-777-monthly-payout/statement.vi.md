# Thu nhập tháng của nhân viên

> Chủ đề: **Hàm** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Phòng lương cần tổng thu nhập tháng của từng nhân viên. Hãy dùng lại các hàm nhỏ thay vì một khối code dài.

## Hàm cần viết

```python
def monthly_payout(reps):
    ...
```

## Đối số

- **`reps`**: list các dict, mỗi dòng một dict:
    - `name` (str): nhân viên
    - `base` (int): lương cứng (VND)
    - `sales` (int): doanh số tháng (VND)
    - `target` (int): mục tiêu tháng (VND)

## Yêu cầu

- Thu nhập = lương cứng + hoa hồng lũy tiến (bậc 3% / 5% / 7% tại 50 triệu và 100 triệu, như bài 775) + thưởng KPI.
- Thưởng KPI = 2.000.000 đ khi sales ≥ target, ngược lại 0.
- Trả về `{tên: thu_nhập}` sắp theo thu nhập giảm dần (bằng nhau: tên A→Z).

## Giá trị trả về

Một dict `{tên: thu_nhập}`.

## Ví dụ (Test case 1)

```python
reps = [{'name': 'Son', 'base': 14000000, 'sales': 90000000, 'target': 90000000},
 {'name': 'My', 'base': 14000000, 'sales': 72000000, 'target': 71000000},
 {'name': 'Khoa', 'base': 17000000, 'sales': 58000000, 'target': 75000000},
 {'name': 'Quynh', 'base': 8000000, 'sales': 160000000, 'target': 93000000}]

>>> monthly_payout(reps)
{'Son': 19500000, 'Khoa': 18900000, 'My': 18600000, 'Quynh': 18200000}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
