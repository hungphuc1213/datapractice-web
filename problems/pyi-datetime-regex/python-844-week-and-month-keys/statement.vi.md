# Tạo khóa tuần và tháng

> Chủ đề: **Ngày giờ & biểu thức chính quy** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Báo cáo tuần và tháng cần một khóa kỳ cho mỗi lần giao.

## Hàm cần viết

```python
def period_keys(dates):
    ...
```

## Đối số

- **`dates`**: list các giá trị (str): ngày ISO YYYY-MM-DD

## Yêu cầu

- Khóa tuần: năm ISO và tuần, ví dụ `'2026-W11'` (tuần hai chữ số) từ `date.isocalendar()`.
- Khóa tháng: `'2026-03'`.
- Trả về `(khóa_tuần, khóa_tháng)` cho mỗi ngày. Cẩn thận: 2026-01-01 thuộc tuần ISO 2026-W01.

## Giá trị trả về

List các tuple.

## Ví dụ (Test case 1)

```python
dates = ['2026-01-01', '2026-08-23', '2026-06-06', '2026-03-15', '2026-07-09']

>>> period_keys(dates)
[('2026-W01', '2026-01'),
 ('2026-W34', '2026-08'),
 ('2026-W23', '2026-06'),
 ('2026-W11', '2026-03'),
 ('2026-W28', '2026-07')]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
