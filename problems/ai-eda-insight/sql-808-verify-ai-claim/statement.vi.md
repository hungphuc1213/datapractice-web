# Kiểm chứng nhận định: conversion giảm

> Khóa: **AI for Data Analyst** · Chủ đề: **EDA và insight cùng AI** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Trợ lý AI tóm tắt kết quả trang checkout mới của Kite Commerce: *“Conversion tăng trên mọi thiết bị, nên conversion trung bình cũng tăng.”* Trưởng nhóm sản phẩm lại thấy con số tổng đi theo hướng ngược lại.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
So sánh conversion trước và sau theo từng thiết bị, thêm một dòng Total.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`funnel`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `period` | TEXT | 'before' hoặc 'after' khi đổi trang |
| `device` | TEXT | thiết bị |
| `sessions` | INTEGER | số session |
| `orders` | INTEGER | số đơn |

## Yêu cầu

- Mỗi `device` một dòng, cộng thêm một dòng `Total`.
- `cr_before`, `cr_after` = orders / sessions × 100 (2 chữ số). Với `Total`, lấy tổng orders chia tổng sessions.
- `change_pp` = sau − trước theo điểm phần trăm, tính trên tỷ lệ chưa làm tròn rồi mới làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `device` | thiết bị hoặc 'Total' |
| 2 | `cr_before` | conversion trước (%) |
| 3 | `cr_after` | conversion sau (%) |
| 4 | `change_pp` | thay đổi (điểm %) |

**Sắp xếp:** Thiết bị theo A→Z, `Total` ở cuối.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| device | cr_before | cr_after | change_pp |
|---|---|---|---|
| Desktop | 6.2 | 6.67 | 0.47 |
| Mobile | 1.94 | 2.11 | 0.17 |
| Total | 5.03 | 3.49 | -1.54 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Các dòng thiết bị đã đúng, chỉ có dòng `Total` bị lệch. Bản nháp đang dùng hàm nào để tính dòng này?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Cộng `sessions` và `orders` của mọi thiết bị trước (dùng `UNION ALL` để thêm một thiết bị tên `'Total'`), sau đó mới chia.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
