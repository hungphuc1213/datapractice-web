# Đọc file CSV xuất từ hệ thống

> Chủ đề: **Làm việc với file CSV & JSON** · Độ khó: **dễ** · Dạng bài: **Điền vào chỗ trống** · Ngôn ngữ: **Python**

## Đề bài

App xuất đơn hàng dạng chữ CSV. Hãy biến nó thành list các dict, các trường số phải là số.

Code mẫu có các chỗ trống `___`: thay từng chỗ để hàm chạy đúng.

## Hàm cần viết

```python
def parse_orders(csv_text):
    ...
```

## Đối số

- **`csv_text`**: một giá trị (str): nội dung file orders.csv (tiêu đề + các dòng)

## Yêu cầu

- Đọc bằng `csv.DictReader(io.StringIO(csv_text))`.
- Chuyển `qty` và `price` thành int (DictReader trả mọi giá trị dạng chữ).

## Giá trị trả về

List các dict `{order_id, restaurant, dish, qty, price}`.

## Ví dụ (Test case 1)

```python
csv_text = ('order_id,restaurant,dish,qty,price\n'
 'F0001,R04,che thai,3,65000\n'
 'F0002,R03,banh mi,1,45000\n'
 'F0003,R04,bun cha,1,45000\n'
 'F0004,R02,banh mi,4,25000\n'
 'F0005,R04,pho bo,4,70000')

>>> parse_orders(csv_text)
[{'order_id': 'F0001', 'restaurant': 'R04', 'dish': 'che thai', 'qty': 3, 'price': 65000},
 {'order_id': 'F0002', 'restaurant': 'R03', 'dish': 'banh mi', 'qty': 1, 'price': 45000},
 {'order_id': 'F0003', 'restaurant': 'R04', 'dish': 'bun cha', 'qty': 1, 'price': 45000},
 {'order_id': 'F0004', 'restaurant': 'R02', 'dish': 'banh mi', 'qty': 4, 'price': 25000},
 {'order_id': 'F0005', 'restaurant': 'R04', 'dish': 'pho bo', 'qty': 4, 'price': 70000}]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
