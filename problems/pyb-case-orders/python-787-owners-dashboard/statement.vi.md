# Dashboard cho chủ shop

> Chủ đề: **Tổng hợp: case dữ liệu đơn hàng** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Một hàm trả về sáu con số chủ shop xem mỗi sáng thứ Hai.

## Hàm cần viết

```python
def dashboard(orders):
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

- `revenue`: qty × price của đơn hoàn thành.
- `orders`: số đơn hoàn thành.
- `aov`: revenue / orders, làm tròn 0 chữ số.
- `top_city`: thành phố (strip + upper) có doanh thu hoàn thành cao nhất.
- `top_product`: sản phẩm có doanh thu hoàn thành cao nhất.
- `return_rate`: số đơn trả hàng / tổng số đơn, làm tròn 3 chữ số (trạng thái làm sạch bằng strip + lower).
- Bằng nhau ở top_city / top_product: lấy tên đứng trước theo A→Z.

## Giá trị trả về

Một dict với sáu khóa theo đúng thứ tự.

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

>>> dashboard(orders)
{'revenue': 25520000,
 'orders': 20,
 'aov': 1276000,
 'top_city': 'HN',
 'top_product': 'Wall Clock',
 'return_rate': 0.182}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
