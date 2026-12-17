# Ngày hoạt động của khách trong tháng 1/2026

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

PedalGo ghi nhận các lượt mở khóa xe từ hai nguồn: mở bằng ứng dụng (`app_unlocks`) và mở bằng cách chạm thẻ PedalGo vào trụ (`card_unlocks`). Một khách có thể mở khóa nhiều xe trong ngày, bằng cả hai cách.

## Dữ liệu

**`app_unlocks`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `rider_id` | INTEGER | Mã khách |
| `unlock_date` | DATE | Ngày mở khóa |

**`card_unlocks`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `rider_id` | INTEGER | Mã khách |
| `unlock_date` | DATE | Ngày mở khóa |

## Yêu cầu

- Liệt kê các cặp (`rider_id`, `unlock_date`) **khác nhau** mà khách đã mở khóa ít nhất một xe (bằng app hoặc thẻ), chỉ trong **tháng 1/2026** (từ 2026-01-01 đến 2026-01-31, tính cả hai đầu).
- Mỗi cặp chỉ xuất hiện một lần, kể cả khi khách mở nhiều xe trong ngày hoặc dùng cả hai cách.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `rider_id` | Mã khách |
| 2 | `unlock_date` | Ngày mở khóa |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/6 dòng)

| rider_id | unlock_date |
|---|---|
| 11 | 2026-01-02 |
| 12 | 2026-01-02 |
| 12 | 2026-01-31 |
| 13 | 2026-01-15 |
| 13 | 2026-01-16 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
