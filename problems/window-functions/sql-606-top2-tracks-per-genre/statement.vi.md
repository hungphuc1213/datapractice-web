# Top 2 bài được nghe nhiều nhất mỗi thể loại

> Chủ đề: **Window Function chuyên sâu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Mỗi trang thể loại trên màn hình chính hiển thị đúng hai bài nổi bật: hai bài được nghe nhiều nhất của thể loại.

## Dữ liệu

**`tracks`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `track_id` | INTEGER | Mã bài hát (khóa chính, duy nhất) |
| `artist_id` | INTEGER | Nghệ sĩ (FK → `artists.artist_id`), có thể trỏ tới nghệ sĩ không tồn tại |
| `track_title` | TEXT | Tên bài hát |
| `genre` | TEXT | Thể loại của bài hát, có thể NULL (chưa gắn thẻ) |
| `release_year` | INTEGER | Năm phát hành, có thể NULL (không rõ) |
| `length_sec` | INTEGER | Độ dài bài hát (giây), có thể NULL (không rõ) |
| `monthly_streams` | BIGINT | Lượt nghe trong 30 ngày gần nhất, có thể NULL (chưa tính) |

## Yêu cầu

- Chỉ xét các bài đã biết `genre`. Bài có `monthly_streams` là NULL **không** đủ điều kiện (cẩn thận: với `ORDER BY ... DESC`, PostgreSQL xếp NULL lên **đầu**).
- Trong mỗi thể loại, sắp các bài theo `monthly_streams` giảm dần; khi hai bài cùng lượt nghe, bài có `track_id` nhỏ hơn đứng trước.
- Đánh số các bài theo thứ tự đó bằng `ROW_NUMBER()` và chỉ giữ vị trí 1 và 2. Thể loại chỉ có một bài đủ điều kiện thì trả về một dòng. **Tối đa đúng 2 dòng mỗi thể loại**, kể cả khi có bằng nhau.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `genre` | Thể loại |
| 2 | `position` | 1 hoặc 2 (từ `ROW_NUMBER()`) |
| 3 | `track_id` | Mã bài hát |
| 4 | `track_title` | Tên bài hát |
| 5 | `monthly_streams` | Lượt nghe của bài |

**Sắp xếp:** `genre` ASC, rồi `position` ASC. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| genre | position | track_id | track_title | monthly_streams |
|---|---|---|---|---|
| Electronic | 1 | 6 | Glass Tide | 720000 |
| Electronic | 2 | 15 | Aurora Loop | 720000 |
| Folk | 1 | 16 | Willow and Wire | 95000 |
| Hip-Hop | 1 | 11 | Concrete Psalm | 1900000 |
| Hip-Hop | 2 | 12 | Midnight Ledger | 1100000 |
| Indie | 1 | 4 | Cardboard Kingdom | 610000 |
| Indie | 2 | 5 | Lighthouse Static | 455000 |
| Jazz | 1 | 22 | Low Tide Waltz | 52000 |
| Pop | 1 | 18 | Neon Persimmon | 3100000 |
| Pop | 2 | 2 | Paper Satellites | 2400000 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
