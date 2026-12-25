# Chia kế hoạch năm theo mùa vụ

> Chủ đề: **Dự báo nhu cầu** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Kế hoạch năm 2026 chỉ có một con số cho mỗi sản phẩm. Xe và tài xế lại được đặt theo quý. Chỉ số mùa vụ biến con số cả năm thành bốn quý sát thực tế.

## Dữ liệu

**`sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product` | str | Sản phẩm |
| `year` | int | 2024 hoặc 2025 |
| `quarter` | int | 1 đến 4 |
| `units` | int | Số pallet đã gửi; năm 2025 cao hơn 2024 nhiều |

**`plan_2026`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product` | str | Sản phẩm |
| `annual_units` | int | Số pallet kế hoạch cả năm |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(sales, plan_2026):
    ...
```

## Yêu cầu

- Với từng năm, tỷ số = số lượng của quý / quý trung bình của **cùng sản phẩm và cùng năm**. Cách này loại bỏ tăng trưởng.
- `seasonal_index` = trung bình của hai tỷ số, 3 chữ số. 1,3 nghĩa là cao hơn quý bình thường 30%.
- `plan_units` = `annual_units` / 4 × chỉ số (chưa làm tròn), 0 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product` | Sản phẩm |
| 2 | `quarter` | Quý |
| 3 | `seasonal_index` | Chỉ số mùa vụ |
| 4 | `plan_units` | Kế hoạch 2026 |

**Sắp xếp:** `product` A → Z, rồi `quarter`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| product | quarter | seasonal_index | plan_units |
|---|---|---|---|
| Ice cream | 1 | 0.497 | 435 |
| Ice cream | 2 | 1.288 | 1127 |
| Ice cream | 3 | 1.608 | 1407 |
| Ice cream | 4 | 0.608 | 532 |
| Soup | 1 | 1.472 | 1104 |
| Soup | 2 | 0.718 | 538 |
| Soup | 3 | 0.575 | 431 |
| Soup | 4 | 1.236 | 927 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
