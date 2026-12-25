# Phân luồng: khi nào cần người duyệt?

> Khóa: **AI for Data Analyst** · Chủ đề: **AI workflow và capstone** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Kite Commerce cho mô hình AI đề xuất quyết định hoàn tiền. Quy định chia ba luồng xử lý, và **khoản hoàn tiền lớn luôn cần người duyệt**, dù mô hình tự tin đến đâu.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Chia các yêu cầu hoàn tiền thành auto, review, manual theo routing_rules và tính tỷ lệ sai.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`ai_decisions`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `case_id` | INTEGER | yêu cầu hoàn tiền |
| `confidence` | NUMERIC | điểm tin cậy của mô hình, từ 0 đến 1 |
| `amount` | INTEGER | số tiền hoàn (VND) |
| `is_correct` | BOOLEAN | quyết định đúng (kiểm tra sau) |

**`routing_rules`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `auto_min` | NUMERIC | điểm thấp nhất để tự động (bảng một dòng) |
| `review_min` | NUMERIC | điểm thấp nhất để đưa đi duyệt |
| `review_amount` | INTEGER | từ số tiền này phải có người duyệt |

## Yêu cầu

- `route` = 'manual' khi `confidence` < `review_min`.
- Ngược lại là 'auto' khi `confidence` ≥ `auto_min` **và** `amount` < `review_amount`. Các trường hợp còn lại là 'review'.
- Theo `route`: `cases`, `amount` (tổng tiền), `error_rate` = % trường hợp mô hình quyết định sai (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `route` | 'auto', 'review' hoặc 'manual' |
| 2 | `cases` | số trường hợp |
| 3 | `amount` | tổng tiền hoàn |
| 4 | `error_rate` | % quyết định sai |

**Sắp xếp:** Theo `route` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| route | cases | amount | error_rate |
|---|---|---|---|
| auto | 4 | 2600000 | 25 |
| manual | 14 | 49500000 | 64.29 |
| review | 19 | 43300000 | 47.37 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> `CASE` dừng ở điều kiện đúng đầu tiên. Thử một yêu cầu có confidence 0,97 và số tiền rất lớn: bản nháp đưa nó vào luồng nào?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Xét `confidence < review_min` trước tiên ('manual'). Sau đó 'auto' phải đủ cả hai điều kiện: đủ tự tin và số tiền nhỏ. Còn lại là 'review'.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
