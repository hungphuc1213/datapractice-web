# eNPS có bảo vệ nhóm nhỏ

> Khóa: **HR & People Analytics** · Chủ đề: **Gắn kết và nghỉ việc** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Khảo sát đã đóng. HR đã hứa không ai bị nhận diện. Hãy tính eNPS và giữ lời hứa đó.

## Dữ liệu

**`teams`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `team` | TEXT | team |
| `employees` | INTEGER | số nhân viên được mời |

**`answers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `answer_id` | INTEGER | câu trả lời |
| `team` | TEXT | team |
| `score` | INTEGER | 0 đến 10 |

## Yêu cầu

- Mỗi team một dòng, kể cả team không có câu trả lời.
- `response_rate_pct` = số câu trả lời / số nhân viên × 100, 1 chữ số.
- `enps` = % điểm 9–10 trừ % điểm 0–6, 1 chữ số, tính trên **tất cả** câu trả lời của team. NULL khi có ít hơn 5 câu trả lời.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `team` | team |
| 2 | `employees` | số nhân viên được mời |
| 3 | `answers` | số câu trả lời |
| 4 | `response_rate_pct` | tỷ lệ phản hồi |
| 5 | `enps` | eNPS hoặc NULL |

**Sắp xếp:** Theo `team` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| team | employees | answers | response_rate_pct | enps |
|---|---|---|---|---|
| Backend | 24 | 19 | 79.2 | 47.4 |
| Design | 6 | 4 | 66.7 | NULL |
| Legal | 3 | 0 | 0 | NULL |
| Marketing | 16 | 6 | 37.5 | -16.7 |
| Sales | 30 | 25 | 83.3 | 40 |
| Support | 26 | 15 | 57.7 | -40 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
