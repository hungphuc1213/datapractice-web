# Sửa lỗi sắp xếp

> Chủ đề: **List & tuple** · Độ khó: **dễ** · Dạng bài: **Sửa lỗi** · Ngôn ngữ: **Python**

## Đề bài

Trang danh mục cần liệt kê tên sách từ A→Z, nhưng hàm không trả về gì.

Code mẫu chạy được nhưng cho kết quả sai. Hãy tìm lỗi và sửa.

## Hàm cần viết

```python
def sorted_titles(titles):
    ...
```

## Đối số

- **`titles`**: list các giá trị (str): tên sách

## Yêu cầu

- Trả về tên sách đã sắp theo bảng chữ cái.
- Tìm lý do code mẫu trả về `None`.

## Giá trị trả về

List các tên sách.

## Ví dụ (Test case 1)

```python
titles = ['Educated', 'Mindset', 'Becoming', 'Zero to One', ...]  # 4 trên tổng 6

>>> sorted_titles(titles)
['Becoming', 'Deep Work', 'Educated', 'Mindset', 'Outliers', 'Zero to One']
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
