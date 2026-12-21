# Doanh thu theo tuần và loại trạm (pivot)

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. Nhóm Growth theo dõi doanh thu chuyến theo tuần cho từng loại trạm trên một heatmap. Heatmap cần một **lưới đầy đủ**: mỗi loại trạm và mỗi tuần báo cáo một ô, ghi `0` khi loại trạm không có chuyến hoàn thành nào, để các tuần vắng khách hiện rõ thay vì biến mất.

## Dữ liệu

**`stations`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `station_id` | INTEGER | Mã trạm (khóa chính) |
| `station_name` | TEXT | Tên trạm |
| `station_type` | TEXT | Loại khu vực mà trạm phục vụ |

**`report_weeks`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `week_start` | DATE | Thứ Hai của tuần báo cáo (DATE) |

**`rides`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `ride_id` | INTEGER | Mã chuyến (khóa chính, duy nhất) |
| `rider_id` | INTEGER | Khách đi xe (FK → `riders.rider_id`), có thể NULL (chuyến trả bằng vé khách vãng lai dùng một lần) |
| `station_id` | INTEGER | Trạm xuất phát (FK → `stations.station_id`), có thể NULL hoặc trỏ tới trạm không tồn tại |
| `ride_date` | DATE | Ngày đi |
| `fare` | INTEGER | Cước tính bằng cent Mỹ, luôn > 0 |
| `ride_status` | TEXT | `'completed'` / `'cancelled'` / `'refunded'` |

## Yêu cầu

- Các loại trạm là các giá trị khác nhau của `stations.station_type`. Tạo mọi tổ hợp của một loại trạm và một tuần trong `report_weeks` (nếu có `t` loại trạm khác nhau và `w` tuần, kết quả có đúng `t x w` dòng), kể cả loại trạm mà các trạm chưa từng có chuyến hoàn thành.
- Tuần tính từ **Thứ Hai đến Chủ Nhật**: một chuyến thuộc tuần có `week_start <= ride_date < week_start + 7 ngày`. Ví dụ, Chủ Nhật `2026-03-08` thuộc tuần `2026-03-02`, còn Thứ Hai `2026-03-09` chỉ thuộc tuần `2026-03-09`.
- Chỉ tính chuyến **hoàn thành**: `ride_status = 'completed'`. Một chuyến thuộc loại trạm của trạm xuất phát.
- `ride_count` = số chuyến hoàn thành trong ô; `total_revenue` = tổng `fare` của chúng. Ô không có chuyến hoàn thành hiển thị `0` cho cả hai (không phải NULL). Các chuyến trông giống hệt nhau nhưng khác `ride_id` là các chuyến riêng biệt.
- Bỏ qua các chuyến có tuần không nằm trong `report_weeks`, và các chuyến có `station_id` NULL hoặc không xác định.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station_type` | Loại trạm |
| 2 | `week_start` | Tuần (DATE, ngày Thứ Hai) |
| 3 | `ride_count` | Số chuyến hoàn thành của loại trạm và tuần đó |
| 4 | `total_revenue` | Tổng `fare`, 0 nếu không có |

**Sắp xếp:** `station_type` tăng dần, rồi `week_start` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| station_type | week_start | ride_count | total_revenue |
|---|---|---|---|
| Business District | 2026-03-02 | 0 | 0 |
| Business District | 2026-03-09 | 0 | 0 |
| Business District | 2026-03-16 | 2 | 55 |
| Office Park | 2026-03-02 | 0 | 0 |
| Office Park | 2026-03-09 | 0 | 0 |
| Office Park | 2026-03-16 | 0 | 0 |
| Shopping Street | 2026-03-02 | 0 | 0 |
| Shopping Street | 2026-03-09 | 1 | 80 |
| Shopping Street | 2026-03-16 | 0 | 0 |
| Transit Hub | 2026-03-02 | 2 | 24 |
| Transit Hub | 2026-03-09 | 0 | 0 |
| Transit Hub | 2026-03-16 | 2 | 22 |

## Ghi chú

- `CROSS JOIN` trả về mọi cặp dòng từ hai bảng. Tạo lưới từ các loại trạm **khác nhau**, rồi `LEFT JOIN` các chuyến vào để giữ các ô trống.
- Trong PostgreSQL, `DATE_TRUNC('week', d)` trả về ngày Thứ Hai của tuần dưới dạng TIMESTAMP; ép bằng `::date` nếu bạn muốn DATE. Cẩn thận với khoảng: `BETWEEN` tính cả hai đầu.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
