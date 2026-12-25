# Phễu tuyển dụng và chi phí mỗi người tuyển được

> Khóa: **HR & People Analytics** · Chủ đề: **Phân tích tuyển dụng** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Bộ phận tuyển dụng trả tiền cho bốn nguồn. Hãy so sánh từ hồ sơ đầu tiên đến khi nhận offer.

## Dữ liệu

**`applications`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `application_id` | INTEGER | hồ sơ |
| `source` | TEXT | nguồn |
| `interviewed` | TEXT | 'yes' hoặc 'no' |
| `offer` | TEXT | 'none', 'accepted' hoặc 'declined' |

**`source_costs`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `source` | TEXT | nguồn |
| `cost` | INTEGER | tổng chi phí của nguồn (VND) |

## Yêu cầu

- Mỗi nguồn trong `source_costs` **đều có** một dòng, kể cả khi không có hồ sơ.
- `offers` = accepted + declined. `hires` = accepted.
- `offer_acceptance_pct` = hires / offers × 100, 1 chữ số. `cost_per_hire` = chi phí / hires, 0 chữ số. NULL khi mẫu số bằng 0.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `source` | nguồn |
| 2 | `applicants` | số hồ sơ |
| 3 | `interviewed` | được phỏng vấn |
| 4 | `offers` | số offer |
| 5 | `hires` | số người nhận việc |
| 6 | `offer_acceptance_pct` | tỷ lệ nhận offer |
| 7 | `cost_per_hire` | chi phí mỗi người |

**Sắp xếp:** Theo `source` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| source | applicants | interviewed | offers | hires | offer_acceptance_pct | cost_per_hire |
|---|---|---|---|---|---|---|
| Agency | 13 | 10 | 4 | 2 | 50 | 67500000 |
| Job site | 59 | 17 | 5 | 3 | 60 | 24000000 |
| Referral | 13 | 12 | 8 | 6 | 75 | 4166667 |
| University fair | 0 | 0 | 0 | 0 | NULL | NULL |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
