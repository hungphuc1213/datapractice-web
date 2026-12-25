# Capstone: trợ lý AI có đáng tiền không?

> Khóa: **AI for Data Analyst** · Chủ đề: **AI workflow và capstone** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Sau ba tháng, CFO của Kite Commerce hỏi trợ lý AI có đáng tiền không. Mỗi công việc ghi lại thời gian làm thủ công thông thường, thời gian làm với trợ lý, thời gian kiểm tra kết quả và thời gian làm lại khi đầu ra sai (NULL = không phải làm lại).

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Tính số giờ và giá trị mà trợ lý AI tiết kiệm được theo từng loại công việc.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`ai_tasks`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `task_id` | INTEGER | công việc |
| `task_type` | TEXT | loại công việc |
| `manual_min` | INTEGER | số phút khi làm thủ công |
| `ai_min` | INTEGER | số phút làm với trợ lý |
| `review_min` | INTEGER | số phút kiểm tra kết quả |
| `rework_min` | INTEGER | số phút làm lại, có thể NULL |

**`cost_settings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `hourly_cost` | INTEGER | chi phí một giờ làm việc (VND, bảng một dòng) |
| `licence_cost` | INTEGER | chi phí bản quyền cho mỗi loại công việc (VND) |

## Yêu cầu

- Số phút tiết kiệm mỗi việc = `manual_min` − `ai_min` − `review_min` − `rework_min` (rework NULL tính là 0).
- Theo `task_type`: `tasks`, `net_hours` = số phút tiết kiệm / 60 (2 chữ số).
- `net_value` = số phút tiết kiệm / 60 × `hourly_cost` − `licence_cost`, làm tròn đến hàng đơn vị (dùng số giờ chưa làm tròn).
- `rework_rate` = % công việc phải làm lại (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `task_type` | loại công việc |
| 2 | `tasks` | số công việc |
| 3 | `net_hours` | số giờ thực sự tiết kiệm |
| 4 | `net_value` | giá trị sau khi trừ bản quyền (VND) |
| 5 | `rework_rate` | % công việc phải làm lại |

**Sắp xếp:** Theo `net_value` giảm dần, rồi `task_type` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| task_type | tasks | net_hours | net_value | rework_rate |
|---|---|---|---|---|
| Data cleaning | 9 | 4.93 | 241333 | 77.78 |
| Dashboard notes | 7 | 1.97 | -144333 | 71.43 |
| SQL drafting | 9 | 0.45 | -341500 | 44.44 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> `60 - 20 - NULL` ra bao nhiêu? Và `SUM` làm gì với dòng đó? Hãy nhìn vào những việc có `rework_min` để trống.

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Viết `COALESCE(rework_min, 0)` trong phép trừ. Giữ nguyên `COUNT(s.rework_min)`, vì nó đang đếm đúng những việc phải làm lại.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
