# Bảng sách bán chạy

> Chủ đề: **List & tuple** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Tạo bảng top 5 theo doanh thu để trưng bày ở cửa hàng.

## Hàm cần viết

```python
def bestseller_board(books):
    ...
```

## Đối số

- **`books`**: list các dict, mỗi dòng một dict:
    - `title` (str): tên sách
    - `sold` (int): số cuốn bán tháng này
    - `price` (int): giá (VND)

## Yêu cầu

- Doanh thu = sold × price.
- Sắp theo doanh thu giảm dần; doanh thu bằng nhau → tên A→Z.
- Trả về 5 cuốn đầu dạng tuple `(hạng, tên, doanh_thu)` với hạng 1-5.

## Giá trị trả về

List 5 tuple.

## Ví dụ (Test case 1)

```python
books = [{'title': 'Thinking Fast', 'sold': 58, 'price': 108000},
 {'title': 'Deep Work', 'sold': 58, 'price': 108000},
 {'title': 'Sapiens', 'sold': 29, 'price': 248000},
 {'title': 'Factfulness', 'sold': 25, 'price': 135000}, ...]  # 4 trên tổng 10

>>> bestseller_board(books)
[(1, 'Mindset', 7375000),
 (2, 'Sapiens', 7192000),
 (3, 'Deep Work', 6264000),
 (4, 'Thinking Fast', 6264000),
 (5, 'Atomic Habits', 4920000)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
