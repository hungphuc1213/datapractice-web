# Giá trị đơn trung bình theo nhóm hàng

> Chủ đề: **Tổng hợp: case dữ liệu đơn hàng** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Nhóm hàng nào có giỏ hàng lớn nhất?

## Hàm cần viết

```python
def aov_by_category(orders):
    ...
```

## Đối số

- **`orders`**: list các dict, mỗi dòng một dict:
    - `order_id` (str): mã đơn
    - `customer` (str): mã khách
    - `city` (str): thành phố, nhập tay (hoa thường, khoảng trắng không đều)
    - `category` (str): nhóm hàng
    - `product` (str): tên sản phẩm
    - `qty` (int): số lượng
    - `price` (int): đơn giá (VND)
    - `status` (str): completed / cancelled / returned (hoa thường, khoảng trắng không đều)
    - `order_date` (str (YYYY-MM-DD)): ngày đặt

## Yêu cầu

- Chỉ đơn hoàn thành.
- Giá trị đơn = qty × price; AOV = tổng giá trị / số đơn, làm tròn 0 chữ số.
- Trả về `{nhóm hàng: aov}` sắp theo AOV giảm dần.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
orders = [{'order_id': 'O0001',
  'customer': 'K004',
  'city': 'dn ',
  'category': 'bathroom',
  'product': 'Shower Rack',
  'qty': 3,
  'price': 320000,
  'status': 'Completed ',
  'order_date': '2026-04-14'},
 {'order_id': 'O0002',
  'customer': 'K004',
  'city': 'Hcm ',
  'category': 'kitchen',
  'product': 'Knife Set',
  'qty': 1,
  'price': 930000,
  'status': 'completed',
  'order_date': '2026-02-08'},
 {'order_id': 'O0003',
  'customer': 'K004',
  'city': 'dn ',
  'category': 'living',
  'product': 'Wall Clock',
  'qty': 4,
  'price': 970000,
  'status': 'cancelled',
  'order_date': '2026-03-07'},
 {'order_id': 'O0004',
  'customer': 'K017',
  'city': 'dn ',
  'category': 'kitchen',
  'product': 'Rice Cooker',
  'qty': 4,
  'price': 310000,
  'status': 'completed',
  'order_date': '2026-02-13'}, ...]  # 4 trên tổng 33

>>> aov_by_category(orders)
{'living': 1514444, 'kitchen': 1447500, 'bathroom': 871429}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
