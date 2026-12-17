# Phễu có thứ tự

> Khóa: **Intermediate SQL** · Chủ đề: **Funnel & conversion** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại Bloomly, một shop hoa online giả lập. Website ghi mọi bước của khách vào bảng `events`; phễu là `visit` → `view_product` → `add_to_cart` → `checkout` → `purchase`. Một bước chỉ được tính nếu xảy ra **sau** bước trước (thêm vào giỏ từ link đã lưu trước khi có lượt visit thì không tính).

## Dữ liệu

**`events`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `user_id` | INTEGER | người dùng |
| `event_time` | TIMESTAMP | thời điểm sự kiện |
| `event` | TEXT | 'visit', 'view_product', 'add_to_cart', 'checkout' hoặc 'purchase' |

## Yêu cầu

- Dùng thời điểm **đầu tiên** mỗi người có từng sự kiện (`MIN(event_time)` theo sự kiện).
- `visited`: số người có visit. `viewed`: số người có view_product đầu tiên từ lúc visit đầu tiên trở đi. `carted`: số người thuộc `viewed` có add_to_cart đầu tiên từ lúc view_product đầu tiên trở đi.
- Trả về một dòng gồm ba con số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `visited` | số người có visit |
| 2 | `viewed` | số người xem sản phẩm sau khi visit |
| 3 | `carted` | số người thêm giỏ sau khi xem |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả mẫu trên dữ liệu ví dụ (1/1 dòng)

| visited | viewed | carted |
|---|---|---|
| 11 | 9 | 2 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
