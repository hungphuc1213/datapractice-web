# CDF thực nghiệm: tỷ lệ đơn giao trong 30, 45 và 60 phút

> Chủ đề: **Phân phối** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShipNow** (hư cấu). Marketing muốn cam kết “giao trong X phút”. CDF thực nghiệm trả lời trực tiếp: bao nhiêu phần trăm đơn được giao trong tối đa X phút?

## Dữ liệu

**`deliveries`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `delivery_id` | int | Đơn giao |
| `city` | str | Thành phố |
| `minutes` | int | Thời gian giao (phút) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(deliveries):
    ...
```

## Yêu cầu

- Mỗi `city` một dòng.
- `within_30_pct`, `within_45_pct`, `within_60_pct` = tỷ lệ đơn có `minutes` **≤** 30, 45, 60, tính theo %.
- **1 chữ số thập phân**. Đơn giao đúng 45 phút được tính là trong 45 phút.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố |
| 2 | `within_30_pct` | % ≤ 30 phút |
| 3 | `within_45_pct` | % ≤ 45 phút |
| 4 | `within_60_pct` | % ≤ 60 phút |

**Sắp xếp:** `city` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| city | within_30_pct | within_45_pct | within_60_pct |
|---|---|---|---|
| Da Nang | 23.3 | 66.7 | 90 |
| HCMC | 43.3 | 86.7 | 100 |
| Hanoi | 36.7 | 83.3 | 93.3 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
