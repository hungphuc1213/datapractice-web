# Ai đang lặng lẽ rời đi?

> Chủ đề: **Retention và churn** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Khách ít khi phàn nàn trước khi hủy. Họ chỉ dùng sản phẩm ít dần. Hãy lập danh sách cần gọi cho đội customer success.

## Dữ liệu

**`accounts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account` | str | Tài khoản |
| `mrr` | int | MRR (nghìn VND) |
| `renewal_date` | datetime64 | Ngày gia hạn kế tiếp |

**`weekly_usage`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `account` | str | Tài khoản |
| `week_start` | datetime64 | Thứ Hai đầu tuần, từ 2026-05-04 đến 2026-06-22; không có dòng khi không hoạt động |
| `actions` | int | Số thao tác trong tuần |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(accounts, weekly_usage):
    ...
```

## Yêu cầu

- `before` = số thao tác trong bốn tuần trước 2026-06-01, `recent` = số thao tác trong bốn tuần từ 2026-06-01. Không có dòng nào thì tính là 0.
- `change_pct` = recent / before − 1 theo %, 1 chữ số, `NaN` khi `before` bằng 0.
- `days_to_renewal` = số ngày từ 2026-06-30 đến ngày gia hạn.
- Mức dùng bị coi là giảm mạnh khi thay đổi chưa làm tròn từ −40% trở xuống. `risk`: giảm mạnh và còn tối đa 60 ngày đến gia hạn → `Call this week`; giảm mạnh → `Watch`; còn lại `OK`.
- `mrr_at_risk` = MRR của tài khoản giảm mạnh, còn lại bằng 0.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `account` | Tài khoản |
| 2 | `before` | Số thao tác tháng 5 |
| 3 | `recent` | Số thao tác tháng 6 |
| 4 | `change_pct` | Mức thay đổi |
| 5 | `days_to_renewal` | Số ngày đến gia hạn |
| 6 | `risk` | Hành động đề xuất |
| 7 | `mrr_at_risk` | MRR có rủi ro |

**Sắp xếp:** `mrr_at_risk` giảm dần, rồi `account`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/14 dòng)

| account | before | recent | change_pct | days_to_renewal | risk | mrr_at_risk |
|---|---|---|---|---|---|---|
| A02 | 180 | 0 | -100 | 123 | Watch | 10900 |
| A11 | 59 | 9 | -84.7 | 106 | Watch | 9800 |
| A08 | 149 | 31 | -79.2 | 53 | Call this week | 8300 |
| A12 | 210 | 98 | -53.3 | 110 | Watch | 7200 |
| A01 | 151 | 48 | -68.2 | 129 | Watch | 6700 |
| A04 | 59 | 27 | -54.2 | 21 | Call this week | 2700 |
| A03 | 225 | 264 | 17.3 | 72 | OK | 0 |
| A05 | 0 | 156 |  | 87 | OK | 0 |
| A06 | 165 | 167 | 1.2 | 121 | OK | 0 |
| A07 | 87 | 58 | -33.3 | 41 | OK | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
