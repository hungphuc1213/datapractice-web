# Chuyển ngày giao hàng sang datetime

> Chủ đề: **Ngày giờ & biểu thức chính quy** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Shipper nhập ngày dạng DD/MM/YYYY. Hệ thống kho cần ngày dạng ISO.

## Hàm cần viết

```python
def to_iso(dates):
    ...
```

## Đối số

- **`dates`**: list các giá trị (str): ngày dạng DD/MM/YYYY

## Yêu cầu

- `'15/03/2026'` → `'2026-03-15'`.
- Dùng `datetime.strptime` và `strftime` (hoặc `.date().isoformat()`).

## Giá trị trả về

List các chuỗi ngày ISO.

## Ví dụ (Test case 1)

```python
dates = ['15/03/2026', '17/10/2026', '14/03/2026', '06/07/2026', '15/04/2026']

>>> to_iso(dates)
['2026-03-15', '2026-10-17', '2026-03-14', '2026-07-06', '2026-04-15']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
