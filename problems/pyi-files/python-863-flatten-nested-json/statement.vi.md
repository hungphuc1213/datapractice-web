# Làm phẳng JSON lồng nhau

> Chủ đề: **Làm việc với file CSV & JSON** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Một bảng cần các cột phẳng, không phải đối tượng lồng nhau.

## Hàm cần viết

```python
def flatten_orders(json_text):
    ...
```

## Đối số

- **`json_text`**: một giá trị (str): một list đơn hàng dạng JSON

## Yêu cầu

- Mỗi đơn một dict phẳng gồm: `order_id`, `restaurant_id`, `customer_name`, `customer_city`, `customer_district`, `voucher_code` (None nếu không có voucher).
- Giữ đúng thứ tự của list.

## Giá trị trả về

List các dict phẳng.

## Ví dụ (Test case 1)

```python
json_text = ('[{"order_id": "F0001", "restaurant_id": "R04", "customer": {"name": "An", "address": '
 '{"city": "HCM", "district": "D11"}}, "items": [{"dish": "banh mi", "qty": 1, "price": '
 '25000}, {"dish": "che thai", "qty": 2, "price": 30000}, {"dish": "tra da", "qty": 1, '
 '"price": 60000}, {"dish": "bun cha", "qty": 1, "price": 50000}], "voucher": {"code": "FR10", '
 '"amount": 10000}}, {"order_id": "F0002", "restaurant_id": "R05", "customer": {"name": "Chi", '
 '"address": {"city": "DN", "district": "D2"}}, "items": [{"dish": "che thai", "qty": 1, '
 '"price": 55000}], "voucher": null}]')

>>> flatten_orders(json_text)
[{'order_id': 'F0001',
  'restaurant_id': 'R04',
  'customer_name': 'An',
  'customer_city': 'HCM',
  'customer_district': 'D11',
  'voucher_code': 'FR10'},
 {'order_id': 'F0002',
  'restaurant_id': 'R05',
  'customer_name': 'Chi',
  'customer_city': 'DN',
  'customer_district': 'D2',
  'voucher_code': None}]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
