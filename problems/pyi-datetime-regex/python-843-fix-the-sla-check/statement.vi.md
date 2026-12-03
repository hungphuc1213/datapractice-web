# Sửa lỗi kiểm tra SLA

> Chủ đề: **Ngày giờ & biểu thức chính quy** · Độ khó: **trung bình** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Báo cáo SLA nói kiện giao ngày 03/03 vẫn đúng hẹn so với ngày hẹn 28/02. Ngày đang bị so sánh như chuỗi.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def late_shipments(shipments):
    ...
```

## Đối số

- **`shipments`**: list các dict, mỗi dòng một dict:
    - `parcel` (str): mã kiện
    - `promised` (str): ngày hẹn DD/MM/YYYY
    - `delivered` (str): ngày giao DD/MM/YYYY

## Yêu cầu

- Trả về mã các kiện giao **sau** ngày hẹn.
- Chuyển chuỗi thành ngày trước khi so sánh.

## Giá trị trả về

List mã kiện.

## Ví dụ (Test case 1)

```python
shipments = [{'parcel': 'P000', 'promised': '28/02/2026', 'delivered': '03/03/2026'},
 {'parcel': 'P002', 'promised': '23/06/2026', 'delivered': '22/06/2026'},
 {'parcel': 'P003', 'promised': '06/04/2026', 'delivered': '03/04/2026'},
 {'parcel': 'P004', 'promised': '14/04/2026', 'delivered': '13/04/2026'},
 {'parcel': 'P005', 'promised': '22/03/2026', 'delivered': '22/03/2026'}]

>>> late_shipments(shipments)
['P000']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
