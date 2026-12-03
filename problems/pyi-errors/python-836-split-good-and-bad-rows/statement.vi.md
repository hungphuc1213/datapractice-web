# Tách dòng hợp lệ và dòng lỗi

> Chủ đề: **Lỗi & kiểm tra dữ liệu** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Các dòng nhập vào được kiểm tra trước khi nạp; mỗi dòng lỗi cần ghi lý do.

## Hàm cần viết

```python
def check_rows(rows):
    ...
```

## Đối số

- **`rows`**: list các dict, mỗi dòng một dict:
    - `row_id` (str): mã dòng
    - `amount` (str): số tiền dạng chữ (có thể trống)
    - `currency` (str): loại tiền (có thể trống)

## Yêu cầu

- Lý do `'missing_amount'` (trống), `'not_a_number'` (`int()` lỗi), `'negative'` (< 0), `'currency'` (không phải VND, không phân biệt hoa thường, hoặc trống), kiểm theo thứ tự này.
- Dòng hợp lệ: status `'ok'`, amount là int, reason `None`.
- Trả về list các dict `{'row_id', 'status', 'amount', 'reason'}`; dòng lỗi có amount `None`.

## Giá trị trả về

List các dict.

## Ví dụ (Test case 1)

```python
rows = [{'row_id': 'R001', 'amount': '-5000', 'currency': 'USD'},
 {'row_id': 'R002', 'amount': '693000', 'currency': 'VND'},
 {'row_id': 'R003', 'amount': '-5000', 'currency': 'VND'},
 {'row_id': 'R004', 'amount': 'abc', 'currency': 'USD'}, ...]  # 4 trên tổng 10

>>> check_rows(rows)
[{'row_id': 'R001', 'status': 'bad', 'amount': None, 'reason': 'negative'},
 {'row_id': 'R002', 'status': 'ok', 'amount': 693000, 'reason': None},
 {'row_id': 'R003', 'status': 'bad', 'amount': None, 'reason': 'negative'},
 {'row_id': 'R004', 'status': 'bad', 'amount': None, 'reason': 'not_a_number'},
 {'row_id': 'R005', 'status': 'bad', 'amount': None, 'reason': 'missing_amount'},
 {'row_id': 'R006', 'status': 'bad', 'amount': None, 'reason': 'negative'},
 {'row_id': 'R007', 'status': 'bad', 'amount': None, 'reason': 'currency'},
 {'row_id': 'R008', 'status': 'ok', 'amount': 198000, 'reason': None}, ...]  # 10 phần tử
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
