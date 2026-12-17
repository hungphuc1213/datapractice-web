# Gộp lượt thuê từ app và ki-ốt

> Chủ đề: **Kết hợp bảng: JOIN & UNION** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

PedalGo còn cho thuê xe theo ngày. Lượt thuê theo ngày đến từ hai nguồn có cùng cấu trúc: thuê qua ứng dụng (`app_rentals`) và thuê trả tiền tại ki-ốt ở trạm (`kiosk_rentals`). Các bảng không có mã lượt thuê; hai lượt thuê khác nhau có thể trùng hệt trạm, ngày và giá.

## Dữ liệu

**`app_rentals`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `station_id` | INTEGER | Mã trạm |
| `rent_date` | DATE | Ngày thuê |
| `fare` | INTEGER | Giá thuê (cent Mỹ) |

**`kiosk_rentals`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `station_id` | INTEGER | Mã trạm |
| `rent_date` | DATE | Ngày thuê |
| `fare` | INTEGER | Giá thuê (cent Mỹ) |

## Yêu cầu

- Gộp cả hai bảng thành một danh sách lượt thuê và thêm cột `channel` cho biết nguồn: `'app'` hoặc `'kiosk'`.
- **Giữ mọi lượt thuê**, kể cả các dòng giống hệt nhau (mỗi dòng là một lượt thuê thật).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `station_id` | Mã trạm |
| 2 | `rent_date` | Ngày thuê |
| 3 | `fare` | Giá thuê |
| 4 | `channel` | `'app'` hoặc `'kiosk'` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/11 dòng)

| station_id | rent_date | fare | channel |
|---|---|---|---|
| 1 | 2026-01-03 | 85 | app |
| 1 | 2026-01-03 | 85 | kiosk |
| 1 | 2026-01-03 | 120 | app |
| 1 | 2026-02-02 | 99 | app |
| 2 | 2026-01-05 | 45 | kiosk |

## Ghi chú

- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
