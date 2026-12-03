# Gắn cờ ngày doanh thu bất thường bằng z-score theo cửa hàng

> Chủ đề: **Độ phân tán & outlier** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **MartGo** (hư cấu). Các cửa hàng có quy mô rất khác nhau, nên một ngưỡng cố định sẽ gắn cờ mọi ngày của cửa hàng lớn. Hãy đo mức bất thường của một ngày **so với chính cửa hàng đó**.

## Dữ liệu

**`daily_revenue`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store` | str | Cửa hàng |
| `date` | datetime64 | Ngày |
| `revenue_m` | float | Doanh thu (triệu VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(daily_revenue):
    ...
```

## Yêu cầu

- Với mỗi cửa hàng, tính mean và SD mẫu (`ddof=1`) của `revenue_m`.
- `z` = (revenue_m − mean cửa hàng) / SD cửa hàng.
- Chỉ trả về những ngày có **|z| > 2**, `z` làm tròn **2 chữ số**.
- `direction` = `'high'` nếu z > 0, ngược lại `'low'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | Cửa hàng |
| 2 | `date` | Ngày |
| 3 | `revenue_m` | Doanh thu |
| 4 | `z` | z-score trong cửa hàng |
| 5 | `direction` | 'high' hoặc 'low' |

**Sắp xếp:** `store` A → Z, rồi `date` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| store | date | revenue_m | z | direction |
|---|---|---|---|---|
| D1 | 2026-05-11 | 126.4 | 2.91 | high |
| D3 | 2026-05-04 | 78.4 | 3.24 | high |
| D7 | 2026-05-03 | 29.2 | -2.43 | low |
| D7 | 2026-05-20 | 84.8 | 2.91 | high |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
