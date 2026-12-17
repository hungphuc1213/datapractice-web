# Chênh lệch lượt nghe so với trung bình thể loại

> Chủ đề: **Window function** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Các curator thể loại muốn biết, với mỗi bài, lượt nghe của nó so với lượt nghe trung bình của các bài cùng thể loại thế nào.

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

- Chỉ xét các bài đã biết `genre` và đã biết `monthly_streams` (cả hai khác NULL).
- `genre_avg_streams` = `monthly_streams` trung bình của các bài được xét **cùng thể loại** (giữ nguyên mọi dòng bài hát; dùng `AVG(...) OVER (PARTITION BY genre)`).
- `diff_from_avg` = `monthly_streams - genre_avg_streams` (dương khi bài có nhiều lượt nghe hơn trung bình thể loại).
- Làm tròn cả `genre_avg_streams` và `diff_from_avg` 2 chữ số thập phân. Tính chênh lệch từ trung bình chính xác, rồi mới làm tròn.
- Thể loại chỉ có một bài thì `diff_from_avg = 0`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `track_id` | Mã bài hát |
| 2 | `track_title` | Tên bài hát |
| 3 | `genre` | Thể loại của bài |
| 4 | `monthly_streams` | Lượt nghe của bài |
| 5 | `genre_avg_streams` | Lượt nghe trung bình của thể loại, 2 chữ số thập phân |
| 6 | `diff_from_avg` | `monthly_streams` trừ trung bình thể loại, 2 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (19/19 dòng)

| track_id | track_title | genre | monthly_streams | genre_avg_streams | diff_from_avg |
|---|---|---|---|---|---|
| 6 | Glass Tide | Electronic | 720000 | 566666.67 | 153333.33 |
| 15 | Aurora Loop | Electronic | 720000 | 566666.67 | 153333.33 |
| 14 | Fjord Pulse | Electronic | 260000 | 566666.67 | -306666.67 |
| 16 | Willow and Wire | Folk | 95000 | 95000.00 | 0.00 |
| 13 | Blue Receipt | Hip-Hop | 640000 | 1213333.33 | -573333.33 |
| 11 | Concrete Psalm | Hip-Hop | 1900000 | 1213333.33 | 686666.67 |
| 12 | Midnight Ledger | Hip-Hop | 1100000 | 1213333.33 | -113333.33 |
| 9 | Slow Lanterns | Indie | 120000 | 278285.71 | -158285.71 |
| 10 | Lemon Sky Motel | Indie | 88000 | 278285.71 | -190285.71 |
| 20 | Harbor Lights Again | Indie | 150000 | 278285.71 | -128285.71 |
| 5 | Lighthouse Static | Indie | 455000 | 278285.71 | 176714.29 |
| 21 | Quiet Engine | Indie | 70000 | 278285.71 | -208285.71 |
| 4 | Cardboard Kingdom | Indie | 610000 | 278285.71 | 331714.29 |
| 8 | Rain on Carver Street | Indie | 455000 | 278285.71 | 176714.29 |
| 22 | Low Tide Waltz | Jazz | 52000 | 52000.00 | 0.00 |
| 18 | Neon Persimmon | Pop | 3100000 | 1932500.00 | 1167500.00 |
| 3 | Night Bus Home | Pop | 980000 | 1932500.00 | -952500.00 |
| 2 | Paper Satellites | Pop | 2400000 | 1932500.00 | 467500.00 |
| 1 | Golden Static | Pop | 1250000 | 1932500.00 | -682500.00 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
