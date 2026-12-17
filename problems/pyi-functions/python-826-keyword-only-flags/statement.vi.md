# Tham số chỉ truyền theo tên (keyword-only)

> Chủ đề: **Hàm nâng cao** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

`ticket_price(90000, True, False)` rất khó đọc. Hãy bắt hai cờ phải truyền theo tên: `ticket_price(90000, member=True)`.

## Hàm cần viết

```python
def ticket_price(base, *, member=False, student=False):
    ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_prices(customers)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`customers`**: list các dict, mỗi dòng một dict:
    - `base` (int): giá vé gốc
    - `member` (bool): thành viên
    - `student` (bool): sinh viên

## Yêu cầu

- Chữ ký hàm: `def ticket_price(base, *, member=False, student=False)`.
- Thành viên giảm 10%, sinh viên giảm 20%; cả hai → chỉ áp mức lớn hơn (20%).
- Làm tròn đến đồng. Bài chấm kiểm tra cả việc gọi theo vị trí `ticket_price(90000, True)` phải báo `TypeError`.

## Giá trị trả về

Bài chấm trả về `{'prices': [...], 'keyword_only': True}`.

## Ví dụ (Test case 1)

```python
customers = [{'base': 90000, 'member': False, 'student': False},
 {'base': 75000, 'member': False, 'student': True},
 {'base': 75000, 'member': True, 'student': False},
 {'base': 75000, 'member': False, 'student': False},
 {'base': 90000, 'member': True, 'student': True}]

>>> run_prices(customers)
{'prices': [90000, 60000, 67500, 75000, 72000], 'keyword_only': True}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
