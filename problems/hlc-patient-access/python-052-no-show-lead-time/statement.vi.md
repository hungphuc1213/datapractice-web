# Hẹn từ lâu, hôm nay quên mất

> Chủ đề: **Lịch hẹn và thời gian chờ** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Lễ tân cho rằng bệnh nhân hay quên những lịch hẹn đặt từ nhiều tuần trước. Hãy kiểm tra, và xem tin nhắn nhắc hẹn có hiệu quả ở mọi nhóm không.

## Dữ liệu

**`appointments`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `appointment_id` | int | Lịch hẹn |
| `booked_on` | datetime64 | Ngày đặt |
| `visit_on` | datetime64 | Ngày khám |
| `reminder` | str | `yes` khi đã gửi tin nhắc |
| `status` | str | `done`, `no_show` hoặc `cancelled` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(appointments):
    ...
```

## Yêu cầu

- Bỏ các lịch đã hủy.
- Lead time = số ngày từ lúc đặt đến ngày khám. Các nhóm: `1) 0-1 days`, `2) 2-7 days`, `3) 8-14 days`, `4) over 14 days`.
- `no_show_pct` = số lượt vắng / số lượt khám × 100, tính chung và tính riêng cho nhóm có và không có tin nhắc. 1 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `lead_group` | Khoảng thời gian đặt trước |
| 2 | `visits` | Số lượt khám dự kiến |
| 3 | `no_show_pct` | No-show rate |
| 4 | `with_reminder_pct` | No-show rate khi có tin nhắc |
| 5 | `without_reminder_pct` | No-show rate khi không có tin nhắc |

**Sắp xếp:** `lead_group`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| lead_group | visits | no_show_pct | with_reminder_pct | without_reminder_pct |
|---|---|---|---|---|
| 1) 0-1 days | 28 | 7.1 | 7.7 | 6.7 |
| 2) 2-7 days | 34 | 8.8 | 6.7 | 10.5 |
| 3) 8-14 days | 30 | 16.7 | 11.8 | 23.1 |
| 4) over 14 days | 35 | 22.9 | 20 | 26.7 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
