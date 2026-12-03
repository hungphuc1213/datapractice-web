# Mô hình chuẩn: xác suất cửa hàng vượt chỉ tiêu ngày

> Chủ đề: **Biến ngẫu nhiên & phân phối thường gặp** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **MartGo** (hư cấu). Doanh thu ngày của mỗi cửa hàng có dạng gần chuẩn. Phòng kinh doanh hỏi mỗi cửa hàng có thể vượt chỉ tiêu ngày mới thường xuyên đến mức nào.

## Dữ liệu

**`daily_revenue`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store` | str | Cửa hàng |
| `day` | int | Số thứ tự ngày |
| `revenue_m` | float | Doanh thu (triệu VND) |

**`targets`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store` | str | Cửa hàng |
| `target_m` | float | Chỉ tiêu ngày (triệu VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(daily_revenue, targets):
    ...
```

## Yêu cầu

- Mỗi cửa hàng trong `targets` một dòng.
- `mean_m` và `sd_m` = mean và SD mẫu (`ddof=1`) của `revenue_m`, **2 chữ số**.
- `p_hit_target` = P(X > target_m) với X ~ Normal(mean, sd), tính từ giá trị chưa làm tròn, **3 chữ số**.
- Gợi ý: P(X > x) = 0.5 · erfc(z / √2) với z = (x − mean) / sd (`math.erfc`).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | Cửa hàng |
| 2 | `mean_m` | Mean |
| 3 | `sd_m` | SD mẫu |
| 4 | `target_m` | Chỉ tiêu |
| 5 | `p_hit_target` | P(doanh thu > chỉ tiêu) |

**Sắp xếp:** `store` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| store | mean_m | sd_m | target_m | p_hit_target |
|---|---|---|---|---|
| D1 | 83.84 | 11.29 | 87 | 0.39 |
| D2 | 73.85 | 12.49 | 82 | 0.257 |
| D3 | 84.86 | 9.45 | 45 | 1 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
