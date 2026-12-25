# Điều gì tạo ra biến động?

> Khóa: **AI for Data Analyst** · Chủ đề: **EDA và insight cùng AI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Trợ lý AI giải thích biến động doanh thu giữa hai quý của Kite Commerce theo category. Các mức đóng góp cộng lại không bằng tổng biến động: có một category đã ngừng bán và một category mới ra mắt.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Tính mức đóng góp của từng category vào thay đổi doanh thu giữa hai quý.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`category_revenue`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `quarter` | TEXT | hai quý, ví dụ '2026-Q1' |
| `category` | TEXT | category |
| `revenue` | BIGINT | doanh thu (VND). Không có dòng = không bán |

## Yêu cầu

- So quý sau với quý trước cho **mọi** category có bán ở ít nhất một quý. Quý không có dữ liệu tính là 0.
- `change` = doanh thu quý sau − doanh thu quý trước.
- `contribution_pp` = change / tổng doanh thu **quý trước** × 100 (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | category |
| 2 | `revenue_before` | quý trước |
| 3 | `revenue_after` | quý sau |
| 4 | `change` | biến động (VND) |
| 5 | `contribution_pp` | điểm % đóng góp vào tăng trưởng |

**Sắp xếp:** Theo `change` tăng dần, rồi `category` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| category | revenue_before | revenue_after | change | contribution_pp |
|---|---|---|---|---|
| Toys | 321000000 | 0 | -321000000 | -23.78 |
| Beauty | 273000000 | 216000000 | -57000000 | -4.22 |
| Fashion | 241000000 | 189000000 | -52000000 | -3.85 |
| Audio | 352000000 | 320000000 | -32000000 | -2.37 |
| Sports | 163000000 | 154000000 | -9000000 | -0.67 |
| Home | 0 | 205000000 | 205000000 | 15.19 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> So số dòng với kết quả mẫu. Những category nào bị thiếu, và chúng được bán ở quý nào?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Không cần join bảng với chính nó. Bạn `GROUP BY category`, lấy doanh thu từng quý bằng `SUM(revenue) FILTER (WHERE quarter = ...)` rồi bọc trong `COALESCE(..., 0)`. Dùng `FULL JOIN` cũng được.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
