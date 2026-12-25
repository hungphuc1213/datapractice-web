# Time to fill không giấu vị trí còn trống

> Khóa: **HR & People Analytics** · Chủ đề: **Phân tích tuyển dụng** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Báo cáo lần trước khen time to fill ngắn, nhưng không nhắc tới những vị trí chưa ai lấp được. Hãy cho thấy cả hai mặt, tính tới 30/6/2026.

## Dữ liệu

**`positions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `position_id` | INTEGER | vị trí |
| `department` | TEXT | phòng ban |
| `opened_on` | DATE | ngày mở |
| `accepted_on` | DATE | ngày nhận offer, NULL = còn trống |

## Yêu cầu

- `median_days_to_fill` = trung vị của `accepted_on` − `opened_on` trên các vị trí đã lấp, 1 chữ số.
- `still_open` = số vị trí chưa có `accepted_on`. `oldest_open_days` = tuổi của vị trí trống lâu nhất tại 2026-06-30, NULL khi không còn vị trí trống.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `department` | phòng ban |
| 2 | `filled` | số vị trí đã lấp |
| 3 | `median_days_to_fill` | trung vị time to fill |
| 4 | `still_open` | số vị trí còn trống |
| 5 | `oldest_open_days` | tuổi của vị trí trống lâu nhất |

**Sắp xếp:** Theo `department` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| department | filled | median_days_to_fill | still_open | oldest_open_days |
|---|---|---|---|---|
| Engineering | 3 | 28 | 2 | 117 |
| Finance | 6 | 31.5 | 1 | 135 |
| Sales | 3 | 52 | 2 | 149 |
| Support | 5 | 34 | 2 | 158 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
