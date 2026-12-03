# Doanh thu theo tháng

> Chủ đề: **Tổng hợp: case dữ liệu đơn hàng** · Độ khó: **khó** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Chủ shop muốn xem doanh thu theo từng tháng.

## Hàm cần viết

```python
def monthly_revenue(orders):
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
- Khóa tháng là 7 ký tự đầu của ngày: `'2026-03-15'` → `'2026-03'`.
- Trả về `{tháng: doanh thu}` theo thứ tự thời gian.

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

>>> monthly_revenue(orders)
{'2026-01': 2950000, '2026-02': 10320000, '2026-03': 7970000, '2026-04': 4280000}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
