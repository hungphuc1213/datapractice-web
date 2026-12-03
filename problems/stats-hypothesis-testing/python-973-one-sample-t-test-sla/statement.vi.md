# Kiểm định t một mẫu: thời gian giao trung bình có vượt SLA 30 phút không?

> Chủ đề: **Kiểm định giả thuyết** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShipNow** (hư cấu). Hợp đồng quy định thời gian giao trung bình không được vượt 30 phút. Mean mẫu bằng 31 có thể chỉ là nhiễu. Kiểm định H₀: μ ≤ 30 với H₁: μ > 30 cho từng thành phố ở mức α = 5%.

## Dữ liệu

**`deliveries`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `delivery_id` | int | Đơn giao |
| `city` | str | Thành phố |
| `minutes` | float | Thời gian giao (phút) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(deliveries):
    ...
```

## Yêu cầu

- Mỗi `city` một dòng với `n` (số đơn giao) và `mean_min` (**2 chữ số**).
- `t_stat` = (mean − 30) / (s / √n), s = SD mẫu (`ddof=1`); **3 chữ số**.
- `breach` = `'yes'` nếu t_stat > **1.645** (giá trị tới hạn một phía 5% khi n lớn), ngược lại `'no'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố |
| 2 | `n` | Số đơn giao |
| 3 | `mean_min` | Số phút trung bình |
| 4 | `t_stat` | Thống kê t |
| 5 | `breach` | 'yes' hoặc 'no' |

**Sắp xếp:** `city` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| city | n | mean_min | t_stat | breach |
|---|---|---|---|---|
| Da Nang | 40 | 26.1 | -3.263 | no |
| HCMC | 40 | 32.01 | 1.76 | yes |
| Hanoi | 40 | 26.44 | -2.662 | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
