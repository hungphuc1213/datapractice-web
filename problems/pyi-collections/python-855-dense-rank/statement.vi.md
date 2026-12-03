# Xếp hạng liền mạch (dense rank)

> Chủ đề: **Bộ công cụ collections** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Bảng xếp hạng hiện thứ hạng cho mọi phim; lượt xem bằng nhau cùng hạng, hạng kế tiếp nối liền không bỏ số (1, 1, 2...).

## Hàm cần viết

```python
def dense_rank(shows):
    ...
```

## Đối số

- **`shows`**: list các dict, mỗi dòng một dict:
    - `title` (str): tên phim
    - `views` (int): lượt xem

## Yêu cầu

- Sắp theo lượt xem (cao → thấp), rồi tên A→Z.
- Trả về `(hạng, tên, lượt_xem)` với dense rank.

## Giá trị trả về

List các tuple.

## Ví dụ (Test case 1)

```python
shows = [{'title': 'Hanoi Heist', 'views': 2100},
 {'title': 'Lotus Code', 'views': 900},
 {'title': 'Bamboo Wall', 'views': 1500},
 {'title': 'Red River', 'views': 900}, ...]  # 4 trên tổng 7

>>> dense_rank(shows)
[(1, 'Monsoon', 3000),
 (1, 'Ocean Glass', 3000),
 (1, 'Tide Line', 3000),
 (2, 'Hanoi Heist', 2100),
 (3, 'Bamboo Wall', 1500),
 (4, 'Lotus Code', 900),
 (4, 'Red River', 900)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
