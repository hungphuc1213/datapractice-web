# Cặp giới thiệu: ai mời ai

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. PedalGo có chương trình mời bạn bè: cột `invited_by` lưu `rider_id` của người đã gửi lời mời.

## Dữ liệu

**`riders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `rider_id` | INTEGER | Mã khách (khóa chính) |
| `rider_name` | TEXT | Tên khách |
| `home_district` | TEXT | Quận nơi ở |
| `joined_on` | DATE | Ngày khách đăng ký PedalGo |
| `invited_by` | INTEGER | `rider_id` của người đã mời khách này (FK → `riders.rider_id`), có thể NULL hoặc trỏ tới khách không tồn tại |

## Yêu cầu

- Với **mọi** khách, hiển thị tên của họ và tên của người đã mời họ.
- Nếu không có người mời (`invited_by` là NULL) hoặc `invited_by` trỏ tới khách không tồn tại → `inviter_name` là NULL.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `rider_id` | Mã khách |
| 2 | `rider_name` | Tên khách |
| 3 | `inviter_name` | Tên người mời, NULL nếu không có |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/10 dòng)

| rider_id | rider_name | inviter_name |
|---|---|---|
| 1 | Alice Carter | NULL |
| 2 | Ben Thompson | Alice Carter |
| 3 | Chloe Lee | Alice Carter |
| 4 | Daniel Price | Ben Thompson |
| 5 | Grace Hall | NULL |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
