# Đọc đơn hàng dạng JSON

> Chủ đề: **Làm việc với file CSV & JSON** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

API trả về đơn hàng dạng JSON. Hãy đọc các trường lồng nhau cần dùng.

## Hàm cần viết

```python
def order_summary(json_text):
    ...
```

## Đối số

- **`json_text`**: một giá trị (str): một đơn hàng dạng JSON (từ API của app)

## Yêu cầu

- `json.loads(json_text)` cho ra một dict.
- Trả về `{'order_id', 'city' (customer → address → city), 'items' (số dòng món), 'total' (tổng qty × price trừ tiền voucher nếu có voucher)}`.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
json_text = ('{"order_id": "F2816", "restaurant_id": "R02", "customer": {"name": "An", "address": {"city": '
 '"HCM", "district": "D10"}}, "items": [{"dish": "che thai", "qty": 1, "price": 45000}, '
 '{"dish": "tra da", "qty": 2, "price": 30000}, {"dish": "com tam", "qty": 1, "price": '
 '45000}], "voucher": {"code": "FR10", "amount": 10000}}')

>>> order_summary(json_text)
{'order_id': 'F2816', 'city': 'HCM', 'items': 3, 'total': 140000}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
