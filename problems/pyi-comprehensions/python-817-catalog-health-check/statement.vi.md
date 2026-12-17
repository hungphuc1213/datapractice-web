# Kiểm tra chất lượng dữ liệu danh mục

> Chủ đề: **Comprehension & cách lặp kiểu Python** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Trước chiến dịch giảm giá, đội danh mục chạy một bước kiểm tra nhanh.

## Hàm cần viết

```python
def catalog_health(products):
    ...
```

## Đối số

- **`products`**: list các dict, mỗi dòng một dict:
    - `sku` (str): mã sản phẩm
    - `brand` (str): thương hiệu
    - `name` (str): tên sản phẩm
    - `price` (int): giá (VND), có thể thiếu
    - `rating` (float): điểm đánh giá trung bình 1-5
    - `stock` (int): số lượng tồn kho

## Yêu cầu

- `missing_price`: các SKU thiếu giá, theo thứ tự.
- `duplicate_names`: tên xuất hiện hơn một lần, sắp A→Z.
- `top_rated`: 3 tên có điểm cao nhất (bằng điểm: tên A→Z).
- `in_stock_pct`: % sản phẩm có stock > 0, làm tròn 1 chữ số.
- Trả về dict với các khóa theo đúng thứ tự.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
products = [{'sku': 'G001',
  'brand': 'Zento',
  'name': 'Tablet Stand',
  'price': 1080000,
  'rating': 4.5,
  'stock': 15},
 {'sku': 'G002',
  'brand': 'Orbi',
  'name': 'Keyboard',
  'price': None,
  'rating': 4.2,
  'stock': 40},
 {'sku': 'G003',
  'brand': 'Pixel',
  'name': 'Charger',
  'price': None,
  'rating': 4.1,
  'stock': 40},
 {'sku': 'G004',
  'brand': 'Zento',
  'name': 'Webcam',
  'price': 3320000,
  'rating': 2.9,
  'stock': 40}, ...]  # 4 trên tổng 9

>>> catalog_health(products)
{'missing_price': ['G002', 'G003', 'G007', 'G008', 'G009'],
 'duplicate_names': ['Charger'],
 'top_rated': ['Power Bank', 'Tablet Stand', 'Keyboard'],
 'in_stock_pct': 77.8}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
