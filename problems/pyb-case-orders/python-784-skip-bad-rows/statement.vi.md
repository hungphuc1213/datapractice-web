# Bỏ qua dòng dữ liệu lỗi

> Chủ đề: **Case study: dữ liệu đơn hàng** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

File xuất này lưu giá dạng chữ, và một số giá là `'n/a'`, `'TBD'` hoặc trống.

## Hàm cần viết

```python
def safe_revenue(orders):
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
    - `price` (str): đơn giá (VND) dạng chữ, có thể là 'n/a' hoặc trống
    - `status` (str): completed / cancelled / returned (hoa thường, khoảng trắng không đều)
    - `order_date` (str (YYYY-MM-DD)): ngày đặt

## Yêu cầu

- Với đơn hoàn thành, chuyển giá bằng `int()`.
- Giá không chuyển được (`ValueError`, hoặc `None` → `TypeError`) thì bỏ qua đơn đó và tính là một dòng lỗi.
- Trả về `(doanh_thu, số_dòng_lỗi)`.

## Giá trị trả về

Một tuple `(int, int)`.

## Ví dụ (Test case 1)

```python
orders = [{'order_id': 'O0001',
  'customer': 'K008',
  'city': 'DN',
  'category': 'living',
  'product': 'Desk Lamp',
  'qty': 2,
  'price': 'TBD',
  'status': 'completed',
  'order_date': '2026-03-06'},
 {'order_id': 'O0002',
  'customer': 'K004',
  'city': ' HCM',
  'category': 'living',
  'product': 'Desk Lamp',
  'qty': 4,
  'price': '200000',
  'status': 'completed',
  'order_date': '2026-03-05'},
 {'order_id': 'O0003',
  'customer': 'K006',
  'city': 'DN',
  'category': 'bathroom',
  'product': 'Shower Rack',
  'qty': 2,
  'price': '630000',
  'status': 'completed',
  'order_date': '2026-02-04'},
 {'order_id': 'O0004',
  'customer': 'K005',
  'city': ' Hn',
  'category': 'storage',
  'product': 'Storage Box',
  'qty': 4,
  'price': '850000',
  'status': 'completed',
  'order_date': '2026-03-06'}, ...]  # 4 trên tổng 44

>>> safe_revenue(orders)
(41020000, 6)
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
