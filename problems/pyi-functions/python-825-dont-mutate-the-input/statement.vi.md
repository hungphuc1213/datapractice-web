# Không sửa dữ liệu đầu vào

> Chủ đề: **Hàm nâng cao** · Độ khó: **trung bình** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

`with_fee(bookings)` cần trả về các bản ghi mới có `total` gồm phí 5.000 đ mỗi vé. Nhưng hàm lại sửa luôn dữ liệu của nơi gọi, làm hỏng báo cáo tài chính phía sau.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def with_fee(bookings):
    ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_with_fee(bookings)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`bookings`**: list các dict, mỗi dòng một dict:
    - `booking_id` (str): mã đặt vé
    - `price` (int): giá vé
    - `tickets` (int): số vé

## Yêu cầu

- `total` = (price + 5000) × tickets.
- Trả về dict mới gồm mọi khóa cũ cộng `total`; giữ nguyên `bookings`.
- Bài chấm kiểm tra cả việc dữ liệu đầu vào không bị thay đổi sau khi gọi.

## Giá trị trả về

Một dict `{'rows': [...], 'input_unchanged': True}` (bài chấm tạo).

## Ví dụ (Test case 1)

```python
bookings = [{'booking_id': 'B001', 'price': 90000, 'tickets': 6},
 {'booking_id': 'B002', 'price': 90000, 'tickets': 5},
 {'booking_id': 'B003', 'price': 90000, 'tickets': 2},
 {'booking_id': 'B004', 'price': 75000, 'tickets': 4}]

>>> run_with_fee(bookings)
{'rows': [('B001', 90000, 570000),
          ('B002', 90000, 475000),
          ('B003', 90000, 190000),
          ('B004', 75000, 320000)],
 'input_unchanged': True}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
