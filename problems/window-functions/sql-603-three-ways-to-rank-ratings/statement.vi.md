# ROW_NUMBER, RANK và DENSE_RANK

> Chủ đề: **Window Function chuyên sâu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Nhóm Playlist đang làm kệ "Người nghe yêu thích" và muốn so sánh ba hàm xếp hạng cạnh nhau trên các điểm số thường bị bằng nhau.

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

**`ratings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `track_id` | INTEGER | Bài hát (FK → `tracks.track_id`, duy nhất), có thể trỏ tới bài không tồn tại |
| `avg_score` | NUMERIC(3,1) | Điểm trung bình của người nghe từ 1.0 đến 5.0 (nhiều bài cùng điểm), có thể NULL |
| `votes` | INTEGER | Số lượt bình chọn tạo nên điểm số |

## Yêu cầu

- Join `ratings` với `tracks` theo `track_id`; đánh giá của bài không có trong `tracks` bị bỏ qua.
- Chỉ xếp hạng các bài có `avg_score` khác NULL **và** `votes` ít nhất 50 (`votes >= 50`). Bài không thỏa quy tắc này không xuất hiện và không chiếm vị trí.
- Cả ba con số đều xếp theo `avg_score` từ cao xuống thấp:
  - `row_num`: `ROW_NUMBER()`; các bài cùng điểm xếp theo `track_id` tăng dần (1, 2, 3, 4, …).
  - `score_rank`: `RANK()` — điểm bằng nhau cùng vị trí và vị trí tiếp theo bị bỏ qua (1, 1, 3, …).
  - `score_dense_rank`: `DENSE_RANK()` — điểm bằng nhau cùng vị trí và không bỏ qua vị trí nào (1, 1, 2, …).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `track_id` | Mã bài hát |
| 2 | `track_title` | Tên bài hát |
| 3 | `avg_score` | Điểm trung bình của người nghe |
| 4 | `row_num` | Vị trí từ `ROW_NUMBER()` |
| 5 | `score_rank` | Vị trí từ `RANK()` |
| 6 | `score_dense_rank` | Vị trí từ `DENSE_RANK()` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (13/13 dòng)

| track_id | track_title | avg_score | row_num | score_rank | score_dense_rank |
|---|---|---|---|---|---|
| 2 | Paper Satellites | 4.6 | 1 | 1 | 1 |
| 5 | Lighthouse Static | 4.6 | 2 | 1 | 1 |
| 11 | Concrete Psalm | 4.6 | 3 | 1 | 1 |
| 6 | Glass Tide | 4.4 | 4 | 4 | 2 |
| 14 | Fjord Pulse | 4.4 | 5 | 4 | 2 |
| 1 | Golden Static | 4.2 | 6 | 6 | 3 |
| 3 | Night Bus Home | 4.2 | 7 | 6 | 3 |
| 8 | Rain on Carver Street | 4.2 | 8 | 6 | 3 |
| 16 | Willow and Wire | 4.1 | 9 | 9 | 4 |
| 18 | Neon Persimmon | 4.0 | 10 | 10 | 5 |
| 4 | Cardboard Kingdom | 3.9 | 11 | 11 | 6 |
| 15 | Aurora Loop | 3.9 | 12 | 11 | 6 |
| 12 | Midnight Ledger | 3.7 | 13 | 13 | 7 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
