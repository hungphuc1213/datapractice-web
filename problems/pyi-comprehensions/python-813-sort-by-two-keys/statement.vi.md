# Sắp xếp theo hai tiêu chí

> Chủ đề: **Comprehension & cách lặp kiểu Python** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Trang "đánh giá cao nhất" liệt kê sản phẩm theo điểm, cùng điểm thì sản phẩm rẻ hơn đứng trước.

## Hàm cần viết

```python
def ranked_names(products):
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

- Sắp theo điểm (cao → thấp), rồi theo giá (thấp → cao).
- Trả về tên sản phẩm.

## Giá trị trả về

List tên sản phẩm.

## Ví dụ (Test case 1)

```python
products = [{'sku': 'G001',
  'brand': 'Zento',
  'name': 'Router',
  'price': 2120000,
  'rating': 3.4,
  'stock': 40},
 {'sku': 'G002',
  'brand': 'Pixel',
  'name': 'Mouse',
  'price': 2130000,
  'rating': 3.4,
  'stock': 3},
 {'sku': 'G003',
  'brand': 'Orbi',
  'name': 'Webcam',
  'price': 1550000,
  'rating': 2.5,
  'stock': 0},
 {'sku': 'G004',
  'brand': 'Kiwi',
  'name': 'Power Bank',
  'price': 1580000,
  'rating': 2.9,
  'stock': 8}, ...]  # 4 trên tổng 10

>>> ranked_names(products)
['Speaker', 'Tablet Stand', 'Earbuds', 'Router', 'Mouse', 'Power Bank', 'Smartwatch', 'Charger', ...]  # 10 phần tử
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
