# Top 5 mà không sắp xếp toàn bộ (heapq)

> Chủ đề: **Module collections** · Độ khó: **trung bình** · Dạng bài: **Viết hàm** · Ngôn ngữ: **Python**

## Đề bài

Với hàng triệu video, sắp xếp toàn bộ chỉ để lấy 5 là lãng phí. `heapq.nlargest` chỉ giữ những video tốt nhất.

## Hàm cần viết

```python
def top_videos(videos):
    ...
```

## Đối số

- **`videos`**: list các dict, mỗi dòng một dict:
    - `title` (str): tên phim
    - `views` (int): lượt xem tuần này

## Yêu cầu

- 5 video nhiều lượt xem nhất dạng `(tên, lượt_xem)`, nhiều nhất trước; bằng nhau → tên A→Z.
- Dùng `heapq.nlargest`; không được dùng `sorted`.

## Giá trị trả về

List 5 tuple.

## Ví dụ (Test case 1)

```python
videos = [{'title': 'Lotus Code', 'views': 39400},
 {'title': 'Neon Alley', 'views': 39400},
 {'title': 'Hanoi Heist', 'views': 30700},
 {'title': 'Red River', 'views': 15900}, ...]  # 4 trên tổng 12

>>> top_videos(videos)
[('Lotus Code', 39400),
 ('Neon Alley', 39400),
 ('Tide Line', 39200),
 ('Hanoi Heist', 30700),
 ('Saigon Diaries', 19700)]
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
