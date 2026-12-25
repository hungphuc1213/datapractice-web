# Luật velocity chống gian lận thẻ

> Khóa: **Banking & Fintech Analytics** · Chủ đề: **Thanh toán và gian lận** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Sen Bank**, một ngân hàng bán lẻ (hư cấu). Kẻ gian thường thử thẻ đánh cắp bằng nhiều giao dịch nhỏ trong vài phút. Team chống gian lận muốn một luật velocity: quá nhiều lần thử trên một thẻ trong thời gian ngắn.

## Dữ liệu

**`card_payments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `payment_id` | INTEGER | lần thanh toán |
| `card_id` | INTEGER | thẻ |
| `paid_at` | TIMESTAMP | thời điểm thử (không trùng trong một thẻ) |
| `amount` | INTEGER | số tiền (VND) |
| `status` | TEXT | 'approved' hoặc 'declined' |

## Yêu cầu

- Với mỗi giao dịch, đếm số lần thử của **cùng thẻ** trong 10 phút trước đó, tính cả chính nó (đúng 10 phút vẫn tính).
- Giao dịch bị **gắn cờ** khi số đếm **từ 4 trở lên**. Lần thử bị từ chối vẫn được đếm vì là một phần của đợt tấn công.
- Chỉ trả về thẻ có ít nhất một giao dịch bị gắn cờ. `flagged_amount` = tổng tiền của các giao dịch bị gắn cờ.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `card_id` | thẻ |
| 2 | `flagged_payments` | số giao dịch bị gắn cờ |
| 3 | `first_flagged_at` | thời điểm cảnh báo đầu tiên |
| 4 | `flagged_amount` | số tiền bị gắn cờ (VND) |

**Sắp xếp:** Theo `flagged_payments` giảm dần, rồi `card_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| card_id | flagged_payments | first_flagged_at | flagged_amount |
|---|---|---|---|
| 101 | 6 | 2026-05-04 10:42:32 | 2360000 |
| 106 | 6 | 2026-05-04 11:19:22 | 2460000 |
| 105 | 5 | 2026-05-04 09:02:13 | 1780000 |
| 102 | 3 | 2026-05-04 10:55:33 | 1540000 |
| 103 | 1 | 2026-05-04 12:25:52 | 810000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
