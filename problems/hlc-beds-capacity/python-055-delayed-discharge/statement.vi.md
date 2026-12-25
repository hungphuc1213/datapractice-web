# Đủ điều kiện về nhà mà vẫn nằm viện

> Chủ đề: **Giường bệnh và số ngày nằm viện** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Bệnh nhân mới phải chờ giường, trong khi có người đã đủ khỏe để về nhà. Hãy tìm lý do chiếm nhiều ngày giường nhất. Đó chưa chắc là lý do hay gặp nhất.

## Dữ liệu

**`discharges`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `stay_id` | int | Đợt nằm viện |
| `ward` | str | Khoa |
| `ready_on` | datetime64 | Ngày bác sĩ cho phép xuất viện |
| `left_on` | datetime64 | Ngày bệnh nhân rời viện |
| `reason` | str | Lý do chậm trễ, trống khi không chậm |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(discharges):
    ...
```

## Yêu cầu

- Độ trễ = số ngày từ `ready_on` đến `left_on`. Chỉ xét bệnh nhân bị chậm (ít nhất 1 ngày).
- `avg_delay` = độ trễ trung bình mỗi bệnh nhân, 1 chữ số.
- `share_pct` = tỷ trọng trong tổng số ngày bị chiếm, 1 chữ số.
- `beds_blocked` = số ngày bị chiếm / 30, 2 chữ số: trung bình mỗi ngày trong tháng 6 có bao nhiêu giường bị chiếm.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `reason` | Lý do |
| 2 | `patients` | Số bệnh nhân bị chậm |
| 3 | `blocked_days` | Số ngày giường bị chiếm |
| 4 | `avg_delay` | Độ trễ trung bình (ngày) |
| 5 | `share_pct` | Tỷ trọng số ngày bị chiếm |
| 6 | `beds_blocked` | Số giường bị chiếm mỗi ngày |

**Sắp xếp:** `blocked_days` giảm dần, rồi `reason`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| reason | patients | blocked_days | avg_delay | share_pct | beds_blocked |
|---|---|---|---|---|---|
| Nursing home place | 4 | 18 | 4.5 | 31.6 | 0.6 |
| Family not ready | 7 | 14 | 2 | 24.6 | 0.47 |
| Waiting for papers | 6 | 14 | 2.3 | 24.6 | 0.47 |
| Transport | 7 | 11 | 1.6 | 19.3 | 0.37 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
