# Danh sách phim theo người dùng (defaultdict)

> Chủ đề: **Module collections** · Độ khó: **dễ** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Đội gợi ý nội dung cần lịch sử xem của từng người dùng.

## Hàm cần viết

```python
def titles_by_user(views):
    ...
```

## Đối số

- **`views`**: list các dict, mỗi dòng một dict:
    - `user` (str): mã người dùng
    - `title` (str): phim đã xem

## Yêu cầu

- `{user: [các phim theo thứ tự xem]}` (giữ cả lượt xem lặp).
- Người dùng sắp A→Z.
- Dùng `collections.defaultdict(list)`.

## Giá trị trả về

Một dict gồm các list.

## Ví dụ (Test case 1)

```python
views = [{'user': 'U03', 'title': 'Bamboo Wall'},
 {'user': 'U03', 'title': 'Neon Alley'},
 {'user': 'U05', 'title': 'Monsoon'},
 {'user': 'U03', 'title': 'Bamboo Wall'}, ...]  # 4 trên tổng 14

>>> titles_by_user(views)
{'U01': ['Bamboo Wall'],
 'U02': ['Neon Alley'],
 'U03': ['Bamboo Wall',
         'Neon Alley',
         'Bamboo Wall',
         'Mekong Nights',
         'Ocean Glass',
         'Neon Alley',
         'Pho Stories'],
 'U04': ['Hanoi Heist'],
 'U05': ['Monsoon'],
 'U06': ['Neon Alley', 'Lotus Code', 'Ocean Glass']}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
