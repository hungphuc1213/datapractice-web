# Báo cáo tháng cho nghệ sĩ Indie đã ký hợp đồng

> Chủ đề: **Window Function chuyên sâu** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Bộ phận Indie chuẩn bị báo cáo tiền bản quyền hằng tháng cho các nghệ sĩ Indie đã ký hợp đồng với hãng đĩa.

## Dữ liệu

**`artists`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `artist_id` | INTEGER | Mã nghệ sĩ (khóa chính, duy nhất) |
| `artist_name` | TEXT | Nghệ danh |
| `genre` | TEXT | Thể loại chính của nghệ sĩ, ví dụ `'Indie'` |
| `home_city` | TEXT | Thành phố quê nhà của nghệ sĩ |
| `label` | TEXT | Hãng đĩa, NULL với nghệ sĩ độc lập (chưa ký hợp đồng) |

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

**`monthly_stats`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `track_id` | INTEGER | Bài hát (FK → `tracks.track_id`), có thể trỏ tới bài không tồn tại |
| `month` | DATE | Ngày đầu tháng, ví dụ `2026-01-01`; (`track_id`, `month`) là duy nhất |
| `streams` | BIGINT | Lượt nghe của bài trong tháng đó, có thể NULL (chưa báo cáo) |

## Yêu cầu

- **Nghệ sĩ được chọn**: nghệ sĩ trong `artists` có `genre` của chính họ là `'Indie'` (thể loại của nghệ sĩ, không phải của bài hát) **và** `label` khác NULL.
- Join `monthly_stats` → `tracks` (theo `track_id`) → `artists` (theo `artist_id`). Dòng của bài hoặc nghệ sĩ không tồn tại bị loại.
- Chỉ dùng các dòng đã biết `streams` (khác NULL).
- Trong mỗi nghệ sĩ, **thứ tự thời gian** là `month` tăng dần, rồi `track_id` tăng dần.
- `cumulative_streams` = tổng `streams` của dòng hiện tại và mọi dòng trước đó của cùng nghệ sĩ theo thứ tự thời gian (các dòng cùng tháng được cộng từng dòng một; dùng khung `ROWS` tường minh).
- `prev_streams` = `streams` của dòng liền trước của cùng nghệ sĩ theo thứ tự thời gian; NULL với dòng đầu tiên.
- `streams_rank` = vị trí của dòng trong nghệ sĩ theo `streams` giảm dần, tính bằng `RANK()` (lượt nghe bằng nhau → cùng hạng, hạng tiếp theo bị bỏ qua).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `artist_id` | Mã nghệ sĩ |
| 2 | `artist_name` | Nghệ danh |
| 3 | `month` | Tháng |
| 4 | `track_id` | Mã bài hát |
| 5 | `track_title` | Tên bài hát |
| 6 | `streams` | Lượt nghe của dòng |
| 7 | `cumulative_streams` | Lượt nghe lũy kế của nghệ sĩ theo thứ tự thời gian |
| 8 | `prev_streams` | Lượt nghe của dòng liền trước của nghệ sĩ, hoặc NULL |
| 9 | `streams_rank` | `RANK()` theo lượt nghe trong nghệ sĩ |

**Sắp xếp:** `artist_id` ASC, `month` ASC, `track_id` ASC. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| artist_id | artist_name | month | track_id | track_title | streams | cumulative_streams | prev_streams | streams_rank |
|---|---|---|---|---|---|---|---|---|
| 2 | The Paper Owls | 2026-01-01 | 4 | Cardboard Kingdom | 31000 | 31000 | NULL | 3 |
| 2 | The Paper Owls | 2026-01-01 | 5 | Lighthouse Static | 40000 | 71000 | 31000 | 2 |
| 2 | The Paper Owls | 2026-02-01 | 4 | Cardboard Kingdom | 29000 | 100000 | 40000 | 4 |
| 2 | The Paper Owls | 2026-03-01 | 5 | Lighthouse Static | 52000 | 152000 | 29000 | 1 |
| 2 | The Paper Owls | 2026-03-01 | 20 | Harbor Lights Again | 29000 | 181000 | 52000 | 4 |
| 4 | Dusk Avenue | 2026-01-01 | 8 | Rain on Carver Street | 37000 | 37000 | NULL | 1 |
| 4 | Dusk Avenue | 2026-01-01 | 9 | Slow Lanterns | 12000 | 49000 | 37000 | 4 |
| 4 | Dusk Avenue | 2026-03-01 | 8 | Rain on Carver Street | 35000 | 84000 | 12000 | 2 |
| 4 | Dusk Avenue | 2026-04-01 | 9 | Slow Lanterns | 15000 | 99000 | 35000 | 3 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
