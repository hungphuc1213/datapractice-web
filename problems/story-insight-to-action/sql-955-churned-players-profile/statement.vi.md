# Ai đã rời bỏ mini-game?

> Khóa: **Data Storytelling** · Chủ đề: **Từ insight đến đề xuất** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Pixel Farm, một mini-game giả lập trong một super-app. Nhiều người chơi đã ngừng chơi trong tháng trước. Product lead hỏi: ai đã rời bỏ, và nên hành động ở đâu trước?

## Dữ liệu

**`players`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `player_id` | INTEGER | người chơi |
| `channel` | TEXT | kênh người chơi biết đến game |
| `join_date` | DATE | ngày chơi đầu tiên |
| `level_reached` | INTEGER | level cao nhất đạt được |
| `is_payer` | BOOLEAN | đã mua vật phẩm trong game |
| `last_active_date` | DATE | ngày chơi gần nhất |

**`report_settings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `snapshot_date` | DATE | ngày phân tích |
| `churn_days` | INTEGER | số ngày không chơi bị coi là rời bỏ |

## Yêu cầu

- Một người chơi **đã rời bỏ** khi `snapshot_date - last_active_date >= churn_days`.
- Chia người chơi theo `channel` và nhóm level: 'early' (level < 5) hoặc 'engaged' (level ≥ 5).
- Theo nhóm: `players`, `churned`, `churn_rate` (%, 2 chữ số), `payer_share` = % người đã rời bỏ trong nhóm là người trả tiền (2 chữ số; NULL nếu không ai rời bỏ).
- Chỉ các nhóm có ít nhất 3 người chơi.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh |
| 2 | `level_group` | 'early' hoặc 'engaged' |
| 3 | `players` | số người chơi |
| 4 | `churned` | số người rời bỏ |
| 5 | `churn_rate` | % rời bỏ |
| 6 | `payer_share` | % người rời bỏ có trả tiền |

**Sắp xếp:** Theo `churn_rate` giảm dần, rồi `channel`, `level_group` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| channel | level_group | players | churned | churn_rate | payer_share |
|---|---|---|---|---|---|
| Push | early | 5 | 3 | 60 | 66.67 |
| Friend invite | engaged | 7 | 3 | 42.86 | 0 |
| Push | engaged | 16 | 4 | 25 | 0 |
| Home banner | engaged | 14 | 3 | 21.43 | 33.33 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
