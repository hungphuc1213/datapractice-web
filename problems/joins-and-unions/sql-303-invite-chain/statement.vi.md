# Chuỗi giới thiệu: người mời, người mời cấp trên và số lượt mời trực tiếp

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PedalGo**, công ty xe đạp chia sẻ trong thành phố. Khách mở khóa xe tại các trạm bằng ứng dụng PedalGo; mỗi chuyến đều được ghi lại kèm giá cước. PedalGo có chương trình mời bạn bè: cột `invited_by` lưu `rider_id` của người đã gửi lời mời. Nhóm Marketing đang thiết kế thưởng hai cấp (người mời và người mời của người mời đều được đi xe miễn phí) và cần, với mỗi khách, hai người phía trên trong chuỗi mời và số người họ mời trực tiếp.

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

- Trả về **mỗi khách một dòng** trong `riders`.
- `inviter_name` = tên người mời của khách (dòng có `rider_id` = `invited_by` của khách). NULL nếu `invited_by` là NULL hoặc trỏ tới `rider_id` không tồn tại.
- `grand_inviter_name` = tên **người mời của người mời**. NULL nếu khách không có người mời tồn tại, hoặc người mời không có người mời tồn tại.
- `direct_invite_count` = số khách có `invited_by` bằng `rider_id` của khách này; `0` nếu họ không mời ai.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `rider_id` | Mã khách |
| 2 | `rider_name` | Tên khách |
| 3 | `inviter_name` | Tên người mời, NULL nếu không có |
| 4 | `grand_inviter_name` | Tên người mời của người mời, NULL nếu không có |
| 5 | `direct_invite_count` | Số khách mà khách này mời trực tiếp |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (12/12 dòng)

| rider_id | rider_name | inviter_name | grand_inviter_name | direct_invite_count |
|---|---|---|---|---|
| 1 | Mira Okafor | NULL | NULL | 2 |
| 2 | Tobias Lind | Mira Okafor | NULL | 2 |
| 3 | Keiko Sato | Mira Okafor | NULL | 1 |
| 4 | Rafael Ortiz | Tobias Lind | Mira Okafor | 1 |
| 5 | Amara Nwosu | Tobias Lind | Mira Okafor | 0 |
| 6 | Jonas Weber | Rafael Ortiz | Tobias Lind | 1 |
| 7 | Lena Fischer | NULL | NULL | 1 |
| 8 | Omar Haddad | Lena Fischer | NULL | 0 |
| 9 | Priya Raman | NULL | NULL | 1 |
| 10 | Felix Brandt | Priya Raman | NULL | 0 |
| 11 | Sana Mir | Keiko Sato | Mira Okafor | 0 |
| 12 | Nora Quinn | Jonas Weber | Rafael Ortiz | 0 |

## Ghi chú

- Join `riders` với chính nó nhiều lần với các alias khác nhau (ví dụ `u` = khách, `r` = người mời, `rr` = người mời của người mời, `d` = lời mời trực tiếp). Mỗi cấp phải đi từ cấp trước, không phải từ khách. Khớp người theo `rider_id`, không bao giờ theo tên.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
