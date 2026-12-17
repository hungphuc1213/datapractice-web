# Tách từng sản phẩm của đơn hàng

> Chủ đề: **Làm việc với file CSV & JSON** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Phân tích theo món cần mỗi món một dòng, không phải mỗi đơn một dòng.

## Hàm cần viết

```python
def line_items(json_text):
    ...
```

## Đối số

- **`json_text`**: một giá trị (str): một list đơn hàng dạng JSON

## Yêu cầu

- Với mỗi đơn và mỗi món của nó: `(order_id, dish, qty, amount)` với amount = qty × price.
- Đơn theo thứ tự list, món theo thứ tự của nó.

## Giá trị trả về

List các tuple.

## Ví dụ (Test case 1)

```python
json_text = ('[{"order_id": "F0001", "restaurant_id": "R04", "customer": {"name": "An", "address": '
 '{"city": "HCM", "district": "D11"}}, "items": [{"dish": "banh mi", "qty": 1, "price": '
 '25000}, {"dish": "che thai", "qty": 2, "price": 30000}, {"dish": "tra da", "qty": 1, '
 '"price": 60000}, {"dish": "bun cha", "qty": 1, "price": 50000}], "voucher": {"code": "FR10", '
 '"amount": 10000}}, {"order_id": "F0002", "restaurant_id": "R05", "customer": {"name": "Chi", '
 '"address": {"city": "DN", "district": "D2"}}, "items": [{"dish": "che thai", "qty": 1, '
 '"price": 55000}], "voucher": null}]')

>>> line_items(json_text)
[('F0001', 'banh mi', 1, 25000),
 ('F0001', 'che thai', 2, 60000),
 ('F0001', 'tra da', 1, 60000),
 ('F0001', 'bun cha', 1, 50000),
 ('F0002', 'che thai', 1, 55000)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
