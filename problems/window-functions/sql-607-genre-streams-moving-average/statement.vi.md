# Trung bình trượt 3 tháng lượt nghe theo thể loại

> Chủ đề: **Window Function chuyên sâu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Nhóm Insights muốn làm mượt đường lượt nghe theo tháng của mỗi thể loại bằng trung bình trượt 3 kỳ.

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

- Join `monthly_stats` với `tracks` theo `track_id` (dòng của bài không tồn tại bị bỏ qua) và dùng `genre` **của bài hát**.
- Chỉ dùng các dòng đã biết `genre` và đã biết `streams`.
- Bước 1: `total_streams` = tổng `streams` theo `genre` và `month`. Tháng không có dòng hợp lệ nào cho một thể loại thì không xuất hiện ở thể loại đó.
- Bước 2: `moving_avg_3` = trung bình của `total_streams` trên dòng hiện tại và **2 dòng trước đó của cùng thể loại** trong kết quả bước 1, sắp theo `month` (khung `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`). "Dòng trước đó" là dòng trước trong kết quả, không phải tháng lịch: nếu một thể loại thiếu tháng Ba, window của tháng Tư là tháng Một, tháng Hai và tháng Tư.
- Hai dòng đầu của một thể loại chỉ lấy trung bình trên các dòng sẵn có (lần lượt 1 và 2 dòng).
- Làm tròn `moving_avg_3` 2 chữ số thập phân.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `genre` | Thể loại của các bài |
| 2 | `month` | Tháng |
| 3 | `total_streams` | Tổng lượt nghe của thể loại trong tháng |
| 4 | `moving_avg_3` | Trung bình trượt trên tối đa 3 dòng của thể loại, 2 chữ số thập phân |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| genre | month | total_streams | moving_avg_3 |
|---|---|---|---|
| Electronic | 2026-01-01 | 64000 | 64000.00 |
| Electronic | 2026-02-01 | 70000 | 67000.00 |
| Electronic | 2026-04-01 | 58000 | 64000.00 |
| Indie | 2026-01-01 | 120000 | 120000.00 |
| Indie | 2026-02-01 | 38000 | 79000.00 |
| Indie | 2026-03-01 | 116000 | 91333.33 |
| Indie | 2026-04-01 | 26000 | 60000.00 |
| Pop | 2026-01-01 | 308000 | 308000.00 |
| Pop | 2026-02-01 | 726000 | 517000.00 |
| Pop | 2026-03-01 | 328000 | 454000.00 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
