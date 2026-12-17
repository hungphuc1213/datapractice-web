# Ghép dữ liệu hai file

> Chủ đề: **Làm việc với file CSV & JSON** · Độ khó: **khó** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Đơn hàng đến từ file CSV, thông tin nhà hàng từ file JSON. Hãy ghép chúng như LEFT JOIN trong SQL.

## Hàm cần viết

```python
def join_files(orders_csv, restaurants_json):
    ...
```

## Đối số

- **`orders_csv`**: một giá trị (str): nội dung orders.csv
- **`restaurants_json`**: một giá trị (str): restaurants.json: {id: {name, city}}

## Yêu cầu

- Với mỗi đơn: `{order_id, restaurant_name, city, amount}` với amount = qty × price.
- Nhà hàng không có trong JSON → tên và thành phố là `None` (vẫn giữ đơn).

## Giá trị trả về

List các dict.

## Ví dụ (Test case 1)

```python
orders_csv = ('order_id,restaurant,dish,qty,price\n'
 'F0001,R04,pho bo,1,55000\n'
 'F0002,R01,pho bo,1,75000\n'
 'F0003,R01,che thai,4,40000\n'
 'F0004,R05,bun cha,2,20000\n'
 'F0005,R03,goi cuon,1,30000\n'
 'F0006,R03,banh mi,4,35000')
restaurants_json = ('{"R01": {"name": "Pho 24h", "city": "HCM"}, "R02": {"name": "Banh Mi Co", "city": "HCM"}, '
 '"R03": {"name": "Bun Cha Ha", "city": "HN"}, "R05": {"name": "Lau Nuong", "city": "DN"}, '
 '"R06": {"name": "Che Ngon", "city": "HN"}}')

>>> join_files(orders_csv, restaurants_json)
[{'order_id': 'F0001', 'restaurant_name': None, 'city': None, 'amount': 55000},
 {'order_id': 'F0002', 'restaurant_name': 'Pho 24h', 'city': 'HCM', 'amount': 75000},
 {'order_id': 'F0003', 'restaurant_name': 'Pho 24h', 'city': 'HCM', 'amount': 160000},
 {'order_id': 'F0004', 'restaurant_name': 'Lau Nuong', 'city': 'DN', 'amount': 40000},
 {'order_id': 'F0005', 'restaurant_name': 'Bun Cha Ha', 'city': 'HN', 'amount': 30000},
 {'order_id': 'F0006', 'restaurant_name': 'Bun Cha Ha', 'city': 'HN', 'amount': 140000}]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
