# Bài dài nhất và ngắn nhất của nghệ sĩ

> Chủ đề: **Window Function chuyên sâu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Trang nghệ sĩ hiển thị một thẻ nhỏ "từ bản dài đến bản ngắn": bài dài nhất và bài ngắn nhất của nghệ sĩ, cạnh mỗi bài hát.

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

- Chỉ xét các bài đã biết `length_sec`.
- Trong mỗi nghệ sĩ (`artist_id`), sắp các bài theo `length_sec` giảm dần, bằng nhau thì theo `track_id` tăng dần.
- `longest_title` = `track_title` của bài **đầu tiên** của nghệ sĩ theo thứ tự đó (dùng `FIRST_VALUE`).
- `shortest_title` = `track_title` của bài **cuối cùng** của nghệ sĩ theo thứ tự đó (dùng `LAST_VALUE`).
- Mọi bài được xét đều được trả về, hai tên bài của nghệ sĩ lặp lại ở mỗi dòng.
- Chú ý: `LAST_VALUE` với khung mặc định chỉ nhìn tới dòng hiện tại. Hãy dùng `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `track_id` | Mã bài hát |
| 2 | `track_title` | Tên bài hát |
| 3 | `artist_id` | Mã nghệ sĩ |
| 4 | `length_sec` | Độ dài bài hát (giây) |
| 5 | `longest_title` | Tên bài dài nhất của nghệ sĩ |
| 6 | `shortest_title` | Tên bài ngắn nhất của nghệ sĩ |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (21/21 dòng)

| track_id | track_title | artist_id | length_sec | longest_title | shortest_title |
|---|---|---|---|---|---|
| 3 | Night Bus Home | 1 | 231 | Night Bus Home | Paper Satellites |
| 1 | Golden Static | 1 | 204 | Night Bus Home | Paper Satellites |
| 2 | Paper Satellites | 1 | 188 | Night Bus Home | Paper Satellites |
| 4 | Cardboard Kingdom | 2 | 245 | Cardboard Kingdom | Lighthouse Static |
| 20 | Harbor Lights Again | 2 | 207 | Cardboard Kingdom | Lighthouse Static |
| 5 | Lighthouse Static | 2 | 199 | Cardboard Kingdom | Lighthouse Static |
| 6 | Glass Tide | 3 | 362 | Glass Tide | Orbit Sketch |
| 7 | Orbit Sketch | 3 | 298 | Glass Tide | Orbit Sketch |
| 10 | Lemon Sky Motel | 4 | 260 | Lemon Sky Motel | Slow Lanterns |
| 8 | Rain on Carver Street | 4 | 214 | Lemon Sky Motel | Slow Lanterns |
| 9 | Slow Lanterns | 4 | 214 | Lemon Sky Motel | Slow Lanterns |
| 12 | Midnight Ledger | 5 | 192 | Midnight Ledger | Concrete Psalm |
| 11 | Concrete Psalm | 5 | 176 | Midnight Ledger | Concrete Psalm |
| 14 | Fjord Pulse | 6 | 415 | Fjord Pulse | Aurora Loop |
| 15 | Aurora Loop | 6 | 330 | Fjord Pulse | Aurora Loop |
| 16 | Willow and Wire | 7 | 238 | Willow and Wire | Turf Smoke |
| 17 | Turf Smoke | 7 | 201 | Willow and Wire | Turf Smoke |
| 18 | Neon Persimmon | 8 | 183 | Neon Persimmon | Second Skin |
| 19 | Second Skin | 8 | 183 | Neon Persimmon | Second Skin |
| 21 | Quiet Engine | 9 | 230 | Quiet Engine | Quiet Engine |
| 22 | Low Tide Waltz | 10 | 312 | Low Tide Waltz | Low Tide Waltz |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
