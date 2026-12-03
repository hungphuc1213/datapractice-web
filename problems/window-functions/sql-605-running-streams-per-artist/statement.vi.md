# Tổng lượt nghe lũy kế theo nghệ sĩ

> Chủ đề: **Window Function chuyên sâu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Bộ phận Tài chính trả tiền bản quyền dựa trên báo cáo lượt nghe tháng và muốn tổng lượt nghe lũy kế cho mỗi nghệ sĩ, theo từng dòng báo cáo.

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

**`monthly_stats`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `track_id` | INTEGER | Bài hát (FK → `tracks.track_id`), có thể trỏ tới bài không tồn tại |
| `month` | DATE | Ngày đầu tháng, ví dụ `2026-01-01`; (`track_id`, `month`) là duy nhất |
| `streams` | BIGINT | Lượt nghe của bài trong tháng đó, có thể NULL (chưa báo cáo) |

## Yêu cầu

- Join `monthly_stats` với `tracks` theo `track_id` để tìm nghệ sĩ của mỗi dòng; dòng của bài không có trong `tracks` bị bỏ qua.
- Chỉ dùng các dòng đã biết `streams` (khác NULL).
- Trong mỗi nghệ sĩ (`tracks.artist_id`), sắp các dòng theo `month` tăng dần, rồi `track_id` tăng dần (nhiều bài của cùng nghệ sĩ trong cùng tháng được cộng từng bài một, theo thứ tự `track_id`).
- `running_streams` = tổng `streams` của dòng hiện tại và **mọi dòng trước đó** của cùng nghệ sĩ theo thứ tự đó.
- Cẩn thận: với `ORDER BY` bên trong `OVER`, khung window mặc định là `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, sẽ cộng cùng lúc mọi dòng có cùng giá trị sắp xếp. Hãy dùng khung tường minh `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` cùng với thứ tự đầy đủ.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `artist_id` | Mã nghệ sĩ |
| 2 | `track_id` | Mã bài hát |
| 3 | `month` | Tháng của dòng báo cáo |
| 4 | `streams` | Lượt nghe của dòng |
| 5 | `running_streams` | Lượt nghe lũy kế của nghệ sĩ tính đến hết dòng này |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (23/23 dòng)

| artist_id | track_id | month | streams | running_streams |
|---|---|---|---|---|
| 1 | 1 | 2026-01-01 | 98000 | 98000 |
| 1 | 2 | 2026-01-01 | 210000 | 308000 |
| 1 | 1 | 2026-02-01 | 91000 | 399000 |
| 1 | 2 | 2026-02-01 | 260000 | 659000 |
| 1 | 3 | 2026-02-01 | 75000 | 734000 |
| 1 | 1 | 2026-03-01 | 88000 | 822000 |
| 1 | 2 | 2026-03-01 | 240000 | 1062000 |
| 2 | 4 | 2026-01-01 | 31000 | 31000 |
| 2 | 5 | 2026-01-01 | 40000 | 71000 |
| 2 | 4 | 2026-02-01 | 29000 | 100000 |
| 2 | 5 | 2026-03-01 | 52000 | 152000 |
| 2 | 20 | 2026-03-01 | 29000 | 181000 |
| 3 | 6 | 2026-01-01 | 64000 | 64000 |
| 3 | 6 | 2026-02-01 | 70000 | 134000 |
| 4 | 8 | 2026-01-01 | 37000 | 37000 |
| 4 | 9 | 2026-01-01 | 12000 | 49000 |
| 4 | 8 | 2026-03-01 | 35000 | 84000 |
| 4 | 9 | 2026-04-01 | 15000 | 99000 |
| 6 | 15 | 2026-04-01 | 58000 | 58000 |
| 7 | 17 | 2026-01-01 | 5000 | 5000 |
| 8 | 18 | 2026-02-01 | 300000 | 300000 |
| 9 | 21 | 2026-02-01 | 9000 | 9000 |
| 9 | 21 | 2026-04-01 | 11000 | 20000 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
