# Retention D1 và D7 theo cohort ngày cài app

> Chủ đề: **Phân tích Cohort & RFM** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Fluentio, ứng dụng học ngoại ngữ trên điện thoại. Bảng `lesson_events` ghi các lượt cài app, bắt đầu và hoàn thành bài học, cài lại và gỡ app. Nhóm Product chia học viên thành **cohort theo ngày cài đặt** và theo dõi tỉ lệ giữ chân Day-1 và Day-7 kinh điển: học viên có quay lại học vào ngày sau khi cài, và một tuần sau đó không?

## Dữ liệu

**`lesson_events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `event_id` | INTEGER | Mã sự kiện (khóa chính, duy nhất) |
| `learner_id` | INTEGER | Học viên, có thể NULL (lỗi tracking) |
| `event_type` | TEXT | `'install'` / `'lesson_start'` / `'lesson_complete'` / `'reinstall'` / `'uninstall'` |
| `event_date` | DATE | Ngày xảy ra sự kiện |

## Yêu cầu

- Bỏ qua các sự kiện có `learner_id` là NULL.
- `install_date` (cohort của học viên) = ngày của sự kiện `'install'` **đầu tiên** của học viên. Một `'install'` sau đó (ví dụ trên thiết bị thứ hai) hay một `'reinstall'` không làm đổi cohort. Học viên không có sự kiện `'install'` nào thì không thuộc cohort nào và bị bỏ qua.
- Học viên **hoạt động trong một ngày** nếu có ít nhất một sự kiện `'lesson_start'` hoặc `'lesson_complete'` vào ngày đó. Các sự kiện `'install'`, `'reinstall'` và `'uninstall'` **không** tính là hoạt động.
- **Giữ chân Day-N**: học viên hoạt động đúng vào ngày `install_date + N` (Day 1 = ngày sau khi cài, Day 7 = bảy ngày sau). Hoạt động vào ngày khác (ví dụ ngày 3, hoặc ngày 8) không được tính cho Day 1 / Day 7.
- `cohort_size` = số học viên trong cohort. `d1_learners` / `d7_learners` = số học viên được giữ chân **khác nhau**.
- `d1_retention_pct = ROUND(d1_learners * 100.0 / cohort_size, 2)`, tương tự cho `d7_retention_pct`. Cohort không giữ chân được ai hiển thị `0` học viên và `0.00` %.
- Mỗi `install_date` có ít nhất một học viên là một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `install_date` | DATE |
| 2 | `cohort_size` | Số học viên cài đặt lần đầu vào ngày đó |
| 3 | `d1_learners` | Số học viên hoạt động ở ngày 1 |
| 4 | `d7_learners` | Số học viên hoạt động ở ngày 7 |
| 5 | `d1_retention_pct` | Phần trăm, 2 chữ số thập phân |
| 6 | `d7_retention_pct` | Phần trăm, 2 chữ số thập phân |

**Sắp xếp:** `install_date` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| install_date | cohort_size | d1_learners | d7_learners | d1_retention_pct | d7_retention_pct |
|---|---|---|---|---|---|
| 2026-03-01 | 3 | 1 | 2 | 33.33 | 66.67 |
| 2026-03-02 | 3 | 1 | 1 | 33.33 | 33.33 |
| 2026-03-03 | 2 | 1 | 1 | 50.00 | 50.00 |
| 2026-03-04 | 1 | 1 | 0 | 100.00 | 0.00 |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
