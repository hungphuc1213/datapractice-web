# Viết gọn báo cáo theo thương hiệu

> Chủ đề: **Comprehension & cách lặp kiểu Python** · Độ khó: **trung bình** · Dạng bài: **Viết lại cho gọn** · Ngôn ngữ: **Python**

## Đề bài

Báo cáo chạy đúng nhưng dài 20 dòng vòng lặp. Hãy viết lại chỉ bằng comprehension (không dùng câu lệnh `for`).

## Hàm cần viết

```python
def brand_report(products):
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

- Với mỗi thương hiệu có ít nhất một sản phẩm điểm từ 4.0: giá trung bình của các sản phẩm đó, làm tròn 0 chữ số.
- Trả về `{thương hiệu: giá trung bình}`, thương hiệu sắp A→Z.
- Không được dùng câu lệnh `for`; được dùng comprehension.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
products = [{'sku': 'G001',
  'brand': 'Zento',
  'name': 'Router',
  'price': 4150000,
  'rating': 3.0,
  'stock': 8},
 {'sku': 'G002',
  'brand': 'Nova',
  'name': 'Keyboard',
  'price': 2440000,
  'rating': 3.7,
  'stock': 0},
 {'sku': 'G003',
  'brand': 'Pixel',
  'name': 'Mouse',
  'price': 1750000,
  'rating': 4.4,
  'stock': 40},
 {'sku': 'G004',
  'brand': 'Orbi',
  'name': 'Charger',
  'price': 3470000,
  'rating': 5.0,
  'stock': 3}, ...]  # 4 trên tổng 10

>>> brand_report(products)
{'Kiwi': 275000, 'Nova': 4030000, 'Orbi': 3470000, 'Pixel': 1750000}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
