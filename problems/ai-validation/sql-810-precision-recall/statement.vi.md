# Precision và recall của bộ phân loại AI

> Khóa: **AI for Data Analyst** · Chủ đề: **Validation và evaluation** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Kite Commerce muốn tự động chuyển ticket bằng một bộ phân loại AI. Hai nhân viên đã gán nhãn thủ công một golden set. Bản đánh giá của trợ lý AI chỉ có các nhãn mà mô hình từng dự đoán, nên không cho thấy có một nhãn hiếm chưa bao giờ được dự đoán.

Vì đang vội, bạn chỉ nhắn cho trợ lý AI một câu:

```prompt-bad
Tính precision và recall cho từng nhãn của bộ phân loại.
```

Query nó viết đã nằm sẵn trong khung code. Query chạy không báo lỗi, nhưng **kết quả chưa đúng**. Bạn hãy tìm chỗ sai và sửa lại, không cần viết lại từ đầu.

## Dữ liệu

**`golden_set`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `ticket_id` | INTEGER | ticket |
| `human_label` | TEXT | nhãn đã kiểm chứng |
| `ai_label` | TEXT | nhãn mô hình dự đoán |

## Yêu cầu

- Mỗi nhãn xuất hiện trong `human_label` **hoặc** `ai_label` là một dòng.
- `tp` = cả hai cùng chọn nhãn, `fp` = chỉ mô hình chọn, `fn` = chỉ con người chọn.
- `precision` = tp / (tp + fp) × 100, `recall` = tp / (tp + fn) × 100 (2 chữ số). NULL khi mẫu số bằng 0.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `label` | nhãn |
| 2 | `tp` | true positive |
| 3 | `fp` | false positive |
| 4 | `fn` | false negative |
| 5 | `precision` | precision (%) |
| 6 | `recall` | recall (%) |

**Sắp xếp:** Theo `label` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| label | tp | fp | fn | precision | recall |
|---|---|---|---|---|---|
| Delivery | 16 | 0 | 6 | 100 | 72.73 |
| Fraud | 0 | 0 | 2 | NULL | 0 |
| Quality | 4 | 4 | 0 | 50 | 100 |
| Refund | 9 | 6 | 2 | 60 | 81.82 |

## Cần gợi ý?

> [!HINT] Gợi ý 1
>
> Kết quả mẫu nhiều hơn bản nháp một nhãn. Nhãn đó nằm ở cột nào của bảng `golden_set`?

> [!HINT] Gợi ý 2 (gần với đáp án)
>
> Danh sách nhãn phải lấy từ cả hai cột: ghép `human_label` và `ai_label` bằng `UNION`. Phần đếm phía dưới đã đúng, không cần sửa.

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
