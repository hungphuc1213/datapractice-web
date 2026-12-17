# Từ khóa xuất hiện nhiều nhất trong phản hồi chuyến

> Chủ đề: **Tổng hợp dữ liệu & hàm có sẵn** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ZipRide, một công ty gọi xe (hư cấu). Sau mỗi chuyến, khách có thể gửi phản hồi tự do, lưu trong bảng `trip_feedback`. Nhóm chất lượng muốn tìm những từ khách dùng nhiều nhất để làm một dashboard phản hồi đơn giản.

## Dữ liệu

**`trip_feedback`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `feedback_id` | INTEGER | Mã phản hồi (khóa chính) |
| `trip_id` | INTEGER | Chuyến mà phản hồi nói đến (một chuyến có thể nhận nhiều phản hồi) |
| `channel` | TEXT | `'app'` / `'email'` |
| `comment` | TEXT | Bình luận khách tự gõ: chữ hoa thường lẫn lộn, có dấu câu, thừa khoảng trắng; có thể NULL |

## Yêu cầu

- Tách mỗi `comment` thành các **từ**: các từ cách nhau bởi một hoặc nhiều ký tự khoảng trắng. Bình luận NULL không có từ nào.
- Làm sạch từng từ: chuyển sang **chữ thường**, rồi xóa mọi ký tự không phải chữ cái `a`–`z` (ví dụ `'Driver,'` → `'driver'`, `'Air-con'` → `'aircon'`, `'10'` → `''`).
- Chỉ giữ các từ đã làm sạch có **ít nhất 5 chữ cái** (`LENGTH(word) >= 5`).
- Với mỗi từ:
  - `occurrences`: số lần từ xuất hiện trong mọi bình luận (một từ lặp lại trong cùng bình luận thì tính mỗi lần).
  - `trip_count`: số **chuyến khác nhau** (`trip_id`) có phản hồi chứa từ đó (nhiều bình luận về cùng một chuyến chỉ tính một lần).
- Chỉ giữ các từ xuất hiện trong phản hồi của **ít nhất 2 chuyến khác nhau**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `word` | Từ chữ thường đã làm sạch |
| 2 | `occurrences` | Tổng số lần xuất hiện |
| 3 | `trip_count` | Số chuyến khác nhau có phản hồi chứa từ này |

**Sắp xếp:** `occurrences` giảm dần, rồi `trip_count` giảm dần, rồi `word` tăng dần.

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| word | occurrences | trip_count |
|---|---|---|
| driver | 6 | 5 |
| smooth | 4 | 3 |
| clean | 2 | 2 |
| driving | 2 | 2 |
| music | 2 | 2 |
| pickup | 2 | 2 |
| polite | 2 | 2 |
| route | 2 | 2 |
| seats | 2 | 2 |
| strange | 2 | 2 |

## Ghi chú

- `regexp_split_to_table(text, '\s+')` (hoặc `string_to_table`) trả về mỗi mảnh một dòng; khoảng trắng đầu/cuối có thể sinh ra mảnh rỗng.
- `regexp_replace(text, '[^a-z]', '', 'g')` xóa các ký tự không mong muốn.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
