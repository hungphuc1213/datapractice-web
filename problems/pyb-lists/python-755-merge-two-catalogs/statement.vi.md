# Gộp hai danh mục sản phẩm

> Chủ đề: **List & tuple** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Hai cửa hàng gộp danh mục cho website mới.

## Hàm cần viết

```python
def merge_catalogs(store_a, store_b):
    ...
```

## Đối số

- **`store_a`**: list các giá trị (str): sách bán ở cửa hàng A
- **`store_b`**: list các giá trị (str): sách bán ở cửa hàng B

## Yêu cầu

- Sách của cửa hàng A trước, rồi đến cửa hàng B.
- Mỗi tên sách một lần, ở vị trí xuất hiện đầu tiên (không trùng).

## Giá trị trả về

List các tên sách.

## Ví dụ (Test case 1)

```python
store_a = ['Factfulness', 'Grit', 'Thinking Fast', 'Mindset']
store_b = ['Thinking Fast', 'Educated', 'The Lean Startup', 'Dune', ...]  # 4 trên tổng 6

>>> merge_catalogs(store_a, store_b)
['Factfulness',
 'Grit',
 'Thinking Fast',
 'Mindset',
 'Educated',
 'The Lean Startup',
 'Dune',
 'Becoming',
 'The Alchemist']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
