# Chuẩn hóa nhãn do AI gán

> Khóa: **AI for Data Analyst** · Chủ đề: **Làm sạch dữ liệu và phân loại text** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Một mô hình AI gán nhãn cho ticket hỗ trợ của Kite Commerce. Mô hình không được cung cấp danh sách cố định nên cùng một chủ đề lại có nhiều cách viết. Team có một bảng nhãn đã duyệt, mọi nhãn khác phải chuyển cho người xem lại.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Đếm số ticket theo nhãn chuẩn, nối bảng tickets với label_map.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`tickets`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `ticket_id` | INTEGER | ticket hỗ trợ |
| `ai_label` | TEXT | nhãn do mô hình viết, có thể NULL |

**`label_map`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `raw_label` | TEXT | cách viết được chấp nhận, chữ thường, không có khoảng trắng hai đầu |
| `clean_label` | TEXT | nhãn đã duyệt |

## Yêu cầu

- So khớp nhãn không phân biệt chữ hoa, chữ thường và khoảng trắng hai đầu.
- `label` = `clean_label` trong bảng map, hoặc `'Needs review'` khi thiếu nhãn hay nhãn không có trong map.
- Theo `label`: `tickets` và `share` = % trên **mọi** ticket (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `label` | nhãn đã duyệt hoặc 'Needs review' |
| 2 | `tickets` | số ticket |
| 3 | `share` | % mọi ticket |

**Sắp xếp:** Theo `tickets` giảm dần, rồi `label` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| label | tickets | share |
|---|---|---|
| Delivery | 15 | 46.88 |
| Refund | 7 | 21.88 |
| Needs review | 5 | 15.63 |
| Product quality | 5 | 15.63 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Cộng cột `tickets` của bản nháp rồi so với số dòng của bảng `tickets`. Những ticket nào đã biến mất?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Giữ lại mọi ticket bằng `LEFT JOIN`, sau đó dùng `COALESCE` để đổi `clean_label` bị thiếu thành `'Needs review'`, cả ở `SELECT` lẫn `GROUP BY`.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
