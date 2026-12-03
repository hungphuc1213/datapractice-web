# Bảng xếp hạng mức độ tương tác

> Chủ đề: **Bộ công cụ collections** · Độ khó: **khó** · Dạng bài: **Case tổng hợp** · Ngôn ngữ: **Python**

## Đề bài

Ảnh chụp mức độ tương tác hằng tuần của đội nội dung.

## Hàm cần viết

```python
def engagement(events):
    ...
```

## Đối số

- **`events`**: list các dict, mỗi dòng một dict:
    - `user` (str): mã người dùng
    - `title` (str): phim đã xem
    - `minutes` (int): số phút xem
    - `day` (int): ngày trong tháng (1-14)

## Yêu cầu

- `top_titles`: 3 phim có nhiều phút xem nhất (bằng nhau: tên A→Z).
- `top_users`: 3 người dùng có nhiều phút xem nhất (bằng nhau: mã A→Z).
- `returning_pct`: % người dùng hoạt động từ 2 ngày khác nhau trở lên, 1 chữ số.
- `avg_minutes_per_user`: tổng phút / số người dùng, 1 chữ số.
- Trả về dict với các khóa theo đúng thứ tự.

## Giá trị trả về

Một dict.

## Ví dụ (Test case 1)

```python
events = [{'user': 'U07', 'title': 'Pho Stories', 'minutes': 59, 'day': 12},
 {'user': 'U06', 'title': 'Saigon Diaries', 'minutes': 21, 'day': 8},
 {'user': 'U07', 'title': 'Lotus Code', 'minutes': 20, 'day': 7},
 {'user': 'U04', 'title': 'Lotus Code', 'minutes': 73, 'day': 3}, ...]  # 4 trên tổng 34

>>> engagement(events)
{'top_titles': ['Lotus Code', 'Ocean Glass', 'Mekong Nights'],
 'top_users': ['U07', 'U03', 'U12'],
 'returning_pct': 81.8,
 'avg_minutes_per_user': 157.2}
```

## Ghi chú

- Hãy **return** kết quả; chỉ `print` là chưa đủ (hàm không có `return` sẽ trả về `None`).
- Hàm được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín: không chép cứng giá trị từ ví dụ.
