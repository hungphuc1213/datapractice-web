# Số năm kể từ bài trước của nghệ sĩ

> Chủ đề: **Window Function chuyên sâu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Nhóm Artist Relations muốn xem mỗi nghệ sĩ ra bài mới đều đặn đến đâu.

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

- Chỉ xét các bài đã biết `release_year`.
- Trong mỗi nghệ sĩ (`artist_id`), sắp các bài theo `release_year` tăng dần; các bài phát hành cùng năm xếp theo `track_id` tăng dần.
- `prev_release_year` = `release_year` của bài **liền trước** của cùng nghệ sĩ theo thứ tự đó (dùng `LAG`). Bài đầu tiên của nghệ sĩ không có bài liền trước → NULL.
- `years_since_prev` = `release_year - prev_release_year`. Giá trị là NULL với bài đầu tiên của nghệ sĩ (**không** thay bằng 0) và bằng 0 khi hai bài của nghệ sĩ ra cùng năm.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `track_id` | Mã bài hát |
| 2 | `track_title` | Tên bài hát |
| 3 | `artist_id` | Mã nghệ sĩ |
| 4 | `release_year` | Năm phát hành |
| 5 | `prev_release_year` | Năm phát hành của bài liền trước của cùng nghệ sĩ, hoặc NULL |
| 6 | `years_since_prev` | Khoảng cách tính bằng năm, hoặc NULL |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (21/21 dòng)

| track_id | track_title | artist_id | release_year | prev_release_year | years_since_prev |
|---|---|---|---|---|---|
| 1 | Golden Static | 1 | 2019 | NULL | NULL |
| 2 | Paper Satellites | 1 | 2021 | 2019 | 2 |
| 3 | Night Bus Home | 1 | 2021 | 2021 | 0 |
| 4 | Cardboard Kingdom | 2 | 2018 | NULL | NULL |
| 5 | Lighthouse Static | 2 | 2022 | 2018 | 4 |
| 20 | Harbor Lights Again | 2 | 2022 | 2022 | 0 |
| 6 | Glass Tide | 3 | 2020 | NULL | NULL |
| 7 | Orbit Sketch | 3 | 2023 | 2020 | 3 |
| 8 | Rain on Carver Street | 4 | 2016 | NULL | NULL |
| 9 | Slow Lanterns | 4 | 2020 | 2016 | 4 |
| 11 | Concrete Psalm | 5 | 2019 | NULL | NULL |
| 12 | Midnight Ledger | 5 | 2019 | 2019 | 0 |
| 13 | Blue Receipt | 5 | 2024 | 2019 | 5 |
| 14 | Fjord Pulse | 6 | 2021 | NULL | NULL |
| 15 | Aurora Loop | 6 | 2021 | 2021 | 0 |
| 16 | Willow and Wire | 7 | 2017 | NULL | NULL |
| 17 | Turf Smoke | 7 | 2022 | 2017 | 5 |
| 18 | Neon Persimmon | 8 | 2020 | NULL | NULL |
| 19 | Second Skin | 8 | 2023 | 2020 | 3 |
| 21 | Quiet Engine | 9 | 2021 | NULL | NULL |
| 22 | Low Tide Waltz | 10 | 2018 | NULL | NULL |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
