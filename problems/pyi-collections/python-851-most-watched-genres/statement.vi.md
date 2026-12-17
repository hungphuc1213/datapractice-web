# Thể loại được xem nhiều nhất (Counter)

> Chủ đề: **Module collections** · Độ khó: **dễ** · Dạng bài: **Viết lại cho gọn** · Ngôn ngữ: **Python**

## Đề bài

Code mẫu đếm bằng dict và tự sắp xếp. Hãy viết lại bằng `collections.Counter`.

## Hàm cần viết

```python
def top_genres(genres, n):
    ...
```

## Đối số

- **`genres`**: list các giá trị (str): thể loại của một lượt xem
- **`n`**: một giá trị (int): số thể loại cần trả về

## Yêu cầu

- Trả về `n` thể loại phổ biến nhất dạng `(thể_loại, lượt_xem)`, nhiều nhất trước.
- Bằng nhau thì giữ thể loại xuất hiện trước trong dữ liệu (đúng như `most_common`).
- Dùng `Counter(...).most_common(n)`.

## Giá trị trả về

List các tuple.

## Ví dụ (Test case 1)

```python
genres = ['romance', 'romance', 'action', 'comedy', ...]  # 4 trên tổng 35
n = 4

>>> top_genres(genres, n)
[('romance', 8), ('action', 8), ('drama', 6), ('comedy', 4)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
