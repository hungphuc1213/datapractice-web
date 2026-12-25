# Thiếu mất ngày cuối tháng

> Khóa: **AI for Data Analyst** · Chủ đề: **Viết SQL cùng AI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Finance chốt tháng tại Kite Commerce bằng một báo cáo thanh toán. Tháng nào số tổng từ bản nháp cũng thấp hơn sao kê ngân hàng, và khoảng lệch luôn xấp xỉ doanh số một ngày.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Tính tổng tiền theo phương thức thanh toán trong kỳ báo cáo.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `payment_id` | INTEGER | lần thanh toán |
| `paid_at` | TIMESTAMP | ngày giờ thanh toán |
| `method` | TEXT | phương thức |
| `amount` | INTEGER | số tiền (VND) |

**`report_period`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `start_date` | DATE | ngày đầu kỳ (bảng một dòng) |
| `end_date` | DATE | ngày cuối kỳ, tính cả ngày này |

## Yêu cầu

- Lấy mọi thanh toán từ đầu ngày `start_date` đến hết ngày `end_date`, bất kể giờ nào.
- Thanh toán lúc 00:00:00 của ngày liền sau `end_date` **không** thuộc kỳ.
- Theo `method`: `payments`, `amount` (tổng tiền) và `share` = % trên tổng tiền (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `method` | phương thức |
| 2 | `payments` | số lần thanh toán |
| 3 | `amount` | tổng tiền |
| 4 | `share` | % tổng tiền |

**Sắp xếp:** Theo `amount` giảm dần, rồi `method` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| method | payments | amount | share |
|---|---|---|---|
| Card | 8 | 3910000 | 36.2 |
| Cash | 11 | 3460000 | 32.04 |
| E-wallet | 8 | 3430000 | 31.76 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> `end_date` là kiểu DATE, nên khi so sánh nó được hiểu là 00:00 của ngày đó. Một giao dịch lúc 15:00 ngày cuối kỳ có lọt qua `BETWEEN` không?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Thay `BETWEEN` bằng hai điều kiện: `>=` ngày đầu kỳ và `<` ngày liền sau ngày cuối kỳ. Trong PostgreSQL, lấy một DATE cộng 1 là ra ngày hôm sau.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
