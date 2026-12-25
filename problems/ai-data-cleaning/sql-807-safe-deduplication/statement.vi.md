# Khử trùng lặp mà không mất khách

> Khóa: **AI for Data Analyst** · Chủ đề: **Làm sạch dữ liệu và phân loại text** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Kite Commerce gộp danh sách khách hàng từ hai hệ thống. Trợ lý AI đề xuất một query khử trùng lặp. Quản lý CRM nhận thấy có người vẫn xuất hiện nhiều lần, trong khi các khách không có e-mail lại bị gộp còn một dòng.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Viết SQL khử trùng lặp khách hàng theo e-mail, giữ bản ghi mới nhất.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`customers_raw`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `record_id` | INTEGER | bản ghi nguồn |
| `email` | TEXT | e-mail như lúc nhập, có thể NULL |
| `city` | TEXT | thành phố |
| `updated_at` | DATE | lần cập nhật cuối |

## Yêu cầu

- `email_key` = e-mail viết thường, bỏ khoảng trắng hai đầu.
- Với mỗi `email_key`, giữ bản ghi có `updated_at` mới nhất. Nếu bằng nhau thì giữ `record_id` lớn nhất.
- Bản ghi không có e-mail thì không so sánh được: giữ lại **tất cả**, với `email_key` là NULL.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `record_id` | bản ghi được giữ |
| 2 | `email_key` | e-mail đã chuẩn hóa |
| 3 | `city` | thành phố |
| 4 | `updated_at` | lần cập nhật cuối |

**Sắp xếp:** Theo `record_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (12/12 dòng)

| record_id | email_key | city | updated_at |
|---|---|---|---|
| 1 | an@example.com | Hue | 2026-06-14 |
| 4 | binh@example.com | Da Nang | 2026-02-22 |
| 6 | chi@example.com | Can Tho | 2026-06-11 |
| 8 | dung@example.com | Can Tho | 2026-01-31 |
| 10 | giang@example.com | Can Tho | 2026-05-06 |
| 12 | hoa@example.com | Can Tho | 2026-06-12 |
| 15 | khanh@example.com | Da Nang | 2026-07-18 |
| 17 | linh@example.com | Ha Noi | 2026-05-22 |
| 18 | minh@example.com | Ha Noi | 2026-03-10 |
| 19 | NULL | Hue | 2026-03-02 |
| 20 | NULL | Ha Noi | 2026-04-11 |
| 22 | tie@example.com | Da Nang | 2026-05-05 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Bản nháp có hai lỗi. Nó hiển thị e-mail đã chuẩn hóa, nhưng `PARTITION BY` đang dùng cột nào? Và những khách không có e-mail thì rơi vào nhóm nào?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Chuẩn hóa e-mail trong CTE đầu tiên, rồi `PARTITION BY` theo cột đã chuẩn hóa. Ở `WHERE` cuối, giữ thêm các dòng có `email_key` là NULL.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
