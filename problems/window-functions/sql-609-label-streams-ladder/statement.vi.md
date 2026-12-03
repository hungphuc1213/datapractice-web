# Bậc thang lượt nghe theo hãng đĩa

> Chủ đề: **Window Function chuyên sâu** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Quản lý hãng đĩa muốn một bậc thang bài hát của hãng: mỗi bài đặt cạnh bài ngay dưới nó về lượt nghe, kèm tỉ trọng trong tổng lượt nghe của hãng.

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

## Yêu cầu

- Join `tracks` với `artists` theo `artist_id` để lấy `label` của mỗi bài; bài có nghệ sĩ không có trong `artists` bị bỏ qua.
- Chỉ xét các bài có nghệ sĩ đã biết `label` (nghệ sĩ độc lập có label NULL bị loại) và đã biết `monthly_streams`.
- Chỉ giữ các hãng có **ít nhất 2** bài như vậy (đếm số bài sau các bộ lọc trên). Hãng chỉ có một bài thì hoàn toàn không xuất hiện.
- Trong mỗi hãng, sắp các bài theo `monthly_streams` giảm dần, bằng nhau thì theo `track_id` tăng dần.
- `next_title`, `next_streams` = tên và `monthly_streams` của bài **kế tiếp** theo thứ tự đó (dùng `LEAD`); NULL với bài cuối cùng của hãng.
- `streams_drop` = `monthly_streams - next_streams` (0 khi bài kế tiếp cùng lượt nghe, NULL với bài cuối).
- `pct_of_label` = `100 * monthly_streams / (tổng monthly_streams của các bài được xét cùng hãng)`, làm tròn 2 chữ số thập phân. Dùng `SUM(...) OVER (PARTITION BY label)`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `track_id` | Mã bài hát |
| 2 | `track_title` | Tên bài hát |
| 3 | `label` | Hãng đĩa của nghệ sĩ |
| 4 | `monthly_streams` | Lượt nghe của bài |
| 5 | `next_title` | Tên bài kế tiếp phía dưới, hoặc NULL |
| 6 | `next_streams` | Lượt nghe của bài kế tiếp phía dưới, hoặc NULL |
| 7 | `streams_drop` | `monthly_streams - next_streams`, hoặc NULL |
| 8 | `pct_of_label` | Tỉ trọng trong tổng lượt nghe của hãng theo %, 2 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (15/15 dòng)

| track_id | track_title | label | monthly_streams | next_title | next_streams | streams_drop | pct_of_label |
|---|---|---|---|---|---|---|---|
| 2 | Paper Satellites | Brightline Records | 2400000 | Golden Static | 1250000 | 1150000 | 45.34 |
| 1 | Golden Static | Brightline Records | 1250000 | Night Bus Home | 980000 | 270000 | 23.62 |
| 3 | Night Bus Home | Brightline Records | 980000 | Rain on Carver Street | 455000 | 525000 | 18.52 |
| 8 | Rain on Carver Street | Brightline Records | 455000 | Slow Lanterns | 120000 | 335000 | 8.60 |
| 9 | Slow Lanterns | Brightline Records | 120000 | Lemon Sky Motel | 88000 | 32000 | 2.27 |
| 10 | Lemon Sky Motel | Brightline Records | 88000 | NULL | NULL | NULL | 1.66 |
| 15 | Aurora Loop | Little Harbor | 720000 | Cardboard Kingdom | 610000 | 110000 | 32.80 |
| 4 | Cardboard Kingdom | Little Harbor | 610000 | Lighthouse Static | 455000 | 155000 | 27.79 |
| 5 | Lighthouse Static | Little Harbor | 455000 | Fjord Pulse | 260000 | 195000 | 20.73 |
| 14 | Fjord Pulse | Little Harbor | 260000 | Harbor Lights Again | 150000 | 110000 | 11.85 |
| 20 | Harbor Lights Again | Little Harbor | 150000 | NULL | NULL | NULL | 6.83 |
| 18 | Neon Persimmon | Northvale Music | 3100000 | Concrete Psalm | 1900000 | 1200000 | 45.99 |
| 11 | Concrete Psalm | Northvale Music | 1900000 | Midnight Ledger | 1100000 | 800000 | 28.19 |
| 12 | Midnight Ledger | Northvale Music | 1100000 | Blue Receipt | 640000 | 460000 | 16.32 |
| 13 | Blue Receipt | Northvale Music | 640000 | NULL | NULL | NULL | 9.50 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
