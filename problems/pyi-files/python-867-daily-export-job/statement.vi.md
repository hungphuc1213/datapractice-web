# Job xuất dữ liệu hằng ngày

> Chủ đề: **Làm việc với file CSV & JSON** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Mỗi đêm một tác vụ đọc API có phân trang và ghi file CSV theo ngày cho phòng tài chính.

## Hàm cần viết

```python
def daily_csv(pages_json):
    ...
```

## Đối số

- **`pages_json`**: một giá trị (str): 3 trang API: [{page, orders: [{id, created_at, status, amount}]}]

## Yêu cầu

- Gộp đơn của mọi trang; giữ `status == 'delivered'`.
- Gom theo ngày (10 ký tự đầu của `created_at`).
- Trả về các dòng CSV dạng list: tiêu đề `'date,orders,revenue'`, rồi mỗi ngày một dòng theo thứ tự ngày, ví dụ `'2026-03-01,3,215000'`.

## Giá trị trả về

List các chuỗi (dòng CSV).

## Ví dụ (Test case 1)

```python
pages_json = ('[{"page": 1, "orders": [{"id": "F0001", "created_at": "2026-03-03T20:36:00", "status": '
 '"cancelled", "amount": 105000}, {"id": "F0002", "created_at": "2026-03-01T11:30:00", '
 '"status": "delivered", "amount": 70000}, {"id": "F0003", "created_at": '
 '"2026-03-01T15:16:00", "status": "delivered", "amount": 155000}]}, {"page": 2, "orders": '
 '[{"id": "F0004", "created_at": "2026-03-03T08:51:00", "status": "cancelled", "amount": '
 '165000}, {"id": "F0005", "created_at": "2026-03-03T11:47:00", "status": "delivered", '
 '"amount": 135000}, {"id": "F0006", "created_at": "2026-03-04T10:40:00", "status": '
 '"delivered", "amount": 70000}]}, {"page": 3, "orders": [{"id": "F0007", "created_at": '
 '"2026-03-01T21:37:00", "status": "cancelled", "amount": 140000}, {"id": "F0008", '
 '"created_at": "2026-03-02T21:27:00", "status": "cancelled", "amount": 165000}, {"id": '
 '"F0009", "created_at": "2026-03-01T18:41:00", "status": "cancelled", "amount": 100000}, '
 '{"id": "F0010", "created_at": "2026-03-02T08:50:00", "status": "delivered", "amount": '
 '200000}]}]')

>>> daily_csv(pages_json)
['date,orders,revenue',
 '2026-03-01,2,225000',
 '2026-03-02,1,200000',
 '2026-03-03,1,135000',
 '2026-03-04,1,70000']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
