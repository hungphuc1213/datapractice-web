# Điểm tín dụng có hiệu quả không?

> Khóa: **Banking & Fintech Analytics** · Chủ đề: **Quyết định cho vay và scorecard** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Team rủi ro duyệt vay dựa trên điểm tín dụng. Một scorecard tốt phải phân tách được khách: nhóm điểm càng cao, bad rate càng thấp. Hãy lập bảng theo dõi.

## Dữ liệu

**`applications`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `app_id` | INTEGER | hồ sơ vay |
| `score` | INTEGER | điểm tín dụng |
| `decision` | TEXT | 'approved' hoặc 'rejected' |

**`loan_performance`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `app_id` | INTEGER | hồ sơ đã duyệt |
| `months_on_book` | INTEGER | số tháng từ khi giải ngân |
| `max_dpd` | INTEGER | số ngày quá hạn cao nhất trong 12 tháng đầu |

## Yêu cầu

- `score_band`: `A 700+`, `B 650-699`, `C 600-649`, `D 550-599`, `E below 550`.
- `approval_rate_pct` = số duyệt / mọi hồ sơ × 100, 2 chữ số.
- `mature_loans` = khoản vay đã duyệt có ít nhất **12** tháng tuổi. Khoản vay trẻ hơn chưa đủ thời gian để trở xấu.
- `bad_rate_pct` = khoản vay đã chín có `max_dpd` ≥ 90 / `mature_loans` × 100, 2 chữ số, NULL khi chưa có khoản nào chín.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `score_band` | nhóm điểm |
| 2 | `applications` | số hồ sơ |
| 3 | `approval_rate_pct` | tỷ lệ duyệt |
| 4 | `mature_loans` | khoản vay đủ tuổi để đánh giá |
| 5 | `bad_rate_pct` | tỷ lệ nợ xấu |

**Sắp xếp:** Theo `score_band` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| score_band | applications | approval_rate_pct | mature_loans | bad_rate_pct |
|---|---|---|---|---|
| A 700+ | 15 | 80 | 11 | 9.09 |
| B 650-699 | 18 | 72.22 | 10 | 40 |
| C 600-649 | 10 | 70 | 6 | 33.33 |
| D 550-599 | 11 | 63.64 | 3 | 66.67 |
| E below 550 | 9 | 22.22 | 2 | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
