# Đếm số ngày làm việc

> Chủ đề: **Ngày giờ & biểu thức chính quy** · Độ khó: **khó** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

SLA giao hàng chỉ tính ngày làm việc.

## Hàm cần viết

```python
def business_days(start, end, holidays):
    ...
```

## Đối số

- **`start`**: một giá trị (str): ngày đầu (ISO)
- **`end`**: một giá trị (str): ngày cuối (ISO)
- **`holidays`**: list các giá trị (str): ngày nghỉ lễ (ISO)

## Yêu cầu

- Đếm số ngày từ `start` đến `end`, **tính cả hai đầu**, là thứ Hai-thứ Sáu và không phải ngày lễ.
- Dùng `timedelta(days=1)` để đi qua từng ngày.

## Giá trị trả về

Một số `int`.

## Ví dụ (Test case 1)

```python
start = '2026-03-11'
end = '2026-04-22'
holidays = ['2026-03-25', '2026-04-01', '2026-12-25']

>>> business_days(start, end, holidays)
29
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
