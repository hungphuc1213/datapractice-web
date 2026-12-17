# Lượt nghe của mỗi bài so với trung bình toàn danh mục

> Chủ đề: **Window function** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Melodia, một dịch vụ nghe nhạc trực tuyến (hư cấu). Dữ liệu là danh mục của Melodia: nghệ sĩ (kèm hãng đĩa), bài hát, điểm đánh giá của người nghe và số lượt nghe theo tháng. Nhóm Editorial muốn xem mỗi bài hát gần đây bên cạnh các con số lượt nghe toàn danh mục, mà không gộp các dòng thành một dòng tóm tắt.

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

- Chỉ xét các bài phát hành **từ 2020 trở đi** (`release_year >= 2020`) và đã biết `monthly_streams` (khác NULL). Bài có `release_year` là NULL không được xét.
- Với **mỗi** bài như vậy, hiển thị `monthly_streams` của nó cùng với giá trị trung bình, nhỏ nhất và lớn nhất của `monthly_streams` trên **mọi bài qua bộ lọc này** (một giá trị lặp lại ở mọi dòng).
- Làm tròn `avg_streams` 2 chữ số thập phân (`ROUND(x::numeric, 2)`). `min_streams` và `max_streams` không làm tròn.
- Gợi ý: hàm tổng hợp với window rỗng, ví dụ `AVG(monthly_streams) OVER ()`, giữ nguyên mọi dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `track_id` | Mã bài hát |
| 2 | `track_title` | Tên bài hát |
| 3 | `monthly_streams` | Lượt nghe của bài |
| 4 | `avg_streams` | Lượt nghe trung bình của các bài đã lọc, 2 chữ số thập phân |
| 5 | `min_streams` | Lượt nghe nhỏ nhất của các bài đã lọc |
| 6 | `max_streams` | Lượt nghe lớn nhất của các bài đã lọc |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| track_id | track_title | monthly_streams | avg_streams | min_streams | max_streams |
|---|---|---|---|---|---|
| 2 | Paper Satellites | 2400000 | 804583.33 | 40000 | 3100000 |
| 3 | Night Bus Home | 980000 | 804583.33 | 40000 | 3100000 |
| 5 | Lighthouse Static | 455000 | 804583.33 | 40000 | 3100000 |
| 6 | Glass Tide | 720000 | 804583.33 | 40000 | 3100000 |
| 9 | Slow Lanterns | 120000 | 804583.33 | 40000 | 3100000 |
| 13 | Blue Receipt | 640000 | 804583.33 | 40000 | 3100000 |
| 14 | Fjord Pulse | 260000 | 804583.33 | 40000 | 3100000 |
| 15 | Aurora Loop | 720000 | 804583.33 | 40000 | 3100000 |
| 17 | Turf Smoke | 40000 | 804583.33 | 40000 | 3100000 |
| 18 | Neon Persimmon | 3100000 | 804583.33 | 40000 | 3100000 |
| 20 | Harbor Lights Again | 150000 | 804583.33 | 40000 | 3100000 |
| 21 | Quiet Engine | 70000 | 804583.33 | 40000 | 3100000 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
