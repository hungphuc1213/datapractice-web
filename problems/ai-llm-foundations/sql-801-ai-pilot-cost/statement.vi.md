# Chi phí thử nghiệm AI là bao nhiêu?

> Khóa: **AI for Data Analyst** · Chủ đề: **Nền tảng LLM cho người làm phân tích** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Kite Commerce, một nhà bán lẻ online giả lập, cho ba team dùng thử một mô hình AI qua API trong một tháng. Nhà cung cấp tính giá input token và output token khác nhau, và cuộc gọi lỗi vẫn bị tính tiền. Finance cần chi phí theo từng team.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Viết SQL tính chi phí token và tỷ lệ thành công của từng team.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`ai_requests`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `request_id` | INTEGER | một lần gọi API |
| `team` | TEXT | team gửi yêu cầu |
| `input_tokens` | INTEGER | số token gửi vào mô hình |
| `output_tokens` | INTEGER | số token mô hình sinh ra |
| `status` | TEXT | 'success' hoặc 'failed' |

**`token_prices`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `input_price` | BIGINT | VND cho 1.000.000 input token (bảng một dòng) |
| `output_price` | BIGINT | VND cho 1.000.000 output token |

## Yêu cầu

- Theo `team`: `requests` = mọi lần gọi, thành công hay không.
- `success_rate` = số lần thành công / mọi lần gọi × 100 (2 chữ số).
- `cost` = (input token × `input_price` + output token × `output_price`) / 1.000.000 trên **mọi** lần gọi (2 chữ số).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `team` | team |
| 2 | `requests` | mọi lần gọi |
| 3 | `success_rate` | % thành công |
| 4 | `cost` | chi phí (VND) |

**Sắp xếp:** Theo `cost` giảm dần, rồi `team` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| team | requests | success_rate | cost |
|---|---|---|---|
| Finance | 13 | 100 | 4129.39 |
| Marketing | 7 | 85.71 | 2107.19 |
| Operations | 8 | 62.5 | 2024.75 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Chạy thử bản nháp rồi so với kết quả mẫu. Chỉ cột `cost` bị lệch, nên các cột còn lại không cần sửa.

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Bảng `token_prices` có hai cột giá. Bản nháp đang dùng mấy cột?

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
