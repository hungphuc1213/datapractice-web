# Loại sách hết hàng

> Chủ đề: **List & tuple** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Website không được hiển thị sách đã hết hàng.

## Hàm cần viết

```python
def in_stock_titles(books):
    ...
```

## Đối số

- **`books`**: list các dict, mỗi dòng một dict:
    - `title` (str): tên sách
    - `stock` (int): số cuốn còn trong kho

## Yêu cầu

- Giữ tên sách có `stock > 0`, đúng thứ tự ban đầu.
- Tạo list **mới**; không xóa phần tử khỏi `books` khi đang duyệt.

## Giá trị trả về

List các tên sách.

## Ví dụ (Test case 1)

```python
books = [{'title': 'Thinking Fast', 'stock': 12},
 {'title': 'Deep Work', 'stock': 0},
 {'title': 'Sapiens', 'stock': 8},
 {'title': 'Factfulness', 'stock': 12}, ...]  # 4 trên tổng 10

>>> in_stock_titles(books)
['Thinking Fast',
 'Sapiens',
 'Factfulness',
 'Becoming',
 'Mindset',
 'The Alchemist',
 'Atomic Habits']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
