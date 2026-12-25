# Đối chiếu báo cáo do AI tạo

> Khóa: **AI for Data Analyst** · Chủ đề: **Validation và evaluation** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Trợ lý AI đã viết bảng doanh thu tháng của Kite Commerce. Trước khi gửi hội đồng quản trị, bạn đối chiếu với hệ thống đơn hàng. Có thể có kênh bị thiếu trong báo cáo, hoặc kênh có trong báo cáo nhưng không tồn tại ở nguồn.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Đối chiếu doanh thu trong ai_report với bảng orders theo từng kênh.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `channel` | TEXT | kênh bán |
| `amount` | BIGINT | giá trị đơn (VND) |
| `status` | TEXT | 'completed' hoặc 'cancelled' |

**`ai_report`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `channel` | TEXT | kênh trong báo cáo |
| `reported_revenue` | BIGINT | doanh thu trong báo cáo (VND) |

## Yêu cầu

- Doanh thu nguồn = tổng `amount` của đơn **completed** theo kênh.
- Mỗi kênh có ở nguồn **hoặc** báo cáo là một dòng. Bên nào không có thì để NULL.
- `status` = 'missing in report' (báo cáo thiếu), 'not in source' (nguồn không có), 'match' khi |reported − source| ≤ 1% của source, còn lại là 'mismatch'.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | kênh |
| 2 | `source_revenue` | doanh thu ở hệ thống nguồn |
| 3 | `reported_revenue` | doanh thu trong báo cáo |
| 4 | `status` | kết quả đối chiếu |

**Sắp xếp:** Theo `channel` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| channel | source_revenue | reported_revenue | status |
|---|---|---|---|
| App | 6340000 | 8025999 | mismatch |
| Kiosk | 8180000 | NULL | missing in report |
| Marketplace | 6280000 | 6311399 | match |
| Partner | NULL | 2500000 | not in source |
| Website | 4370000 | 4391849 | match |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Bản nháp bắt đầu bằng `FROM ai_report`. Một kênh mà báo cáo bỏ quên thì làm sao xuất hiện được?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Dùng `FULL JOIN`, lấy tên kênh từ bên nào có bằng `COALESCE`, và thêm một nhánh `CASE` cho `'missing in report'`.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
