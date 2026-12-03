# Sửa lỗi giá trị mặc định dùng chung

> Chủ đề: **Hàm nâng cao** · Độ khó: **trung bình** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

`book(seat, booked=[])` lẽ ra tạo danh sách đặt chỗ mới cho mỗi khách, nhưng mỗi khách lại thấy cả ghế của khách trước.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def book(seat, booked=...):
    ...
```

Bài chấm chạy code của bạn qua một hàm điều khiển `run_bookings(seats)` trên dữ liệu bên dưới và so sánh kết quả thu được.

## Đối số

- **`seats`**: list các giá trị (str): ghế một khách chọn

## Yêu cầu

- `book(seat)` trả về list mới chỉ có ghế đó; `book(seat, existing)` thêm ghế vào `existing` rồi trả về.
- Bài chấm gọi `book(seat)` cho từng khách và gom kết quả.
- Sửa đối số mặc định.

## Giá trị trả về

Mỗi lần gọi trả về một list ghế.

## Ví dụ (Test case 1)

```python
seats = ['D12', 'E12', 'D3']

>>> run_bookings(seats)
[['D12'], ['E12'], ['D3']]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
