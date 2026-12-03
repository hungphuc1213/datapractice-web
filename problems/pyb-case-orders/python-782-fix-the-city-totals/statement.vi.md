# Sửa lỗi doanh thu theo thành phố

> Chủ đề: **Tổng hợp: case dữ liệu đơn hàng** · Độ khó: **trung bình** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Báo cáo theo thành phố đang hiện `HCM`, `hcm` và `Hcm ` như ba thành phố khác nhau.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def revenue_by_city(orders):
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

- Doanh thu đơn hoàn thành theo thành phố.
- Chuẩn hóa thành phố: strip + chữ hoa.
- Trả về `{thành phố: doanh thu}`, thành phố sắp A→Z.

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

>>> revenue_by_city(orders)
{'DN': 8890000, 'HCM': 4780000, 'HN': 11850000}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
