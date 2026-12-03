# Metric nào biến động cùng doanh thu? Xếp hạng tương quan theo độ mạnh

> Chủ đề: **Tương quan & hồi quy tuyến tính** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopHub** (hư cấu). Trước khi xây mô hình, team muốn xem nhanh: metric tuần nào liên quan mạnh nhất đến doanh thu, theo chiều thuận hoặc nghịch?

## Dữ liệu

**`weekly`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `week` | int | Tuần |
| `revenue_m` | float | Doanh thu (triệu VND) |
| `visits` | int | Lượt truy cập website |
| `ad_spend_m` | float | Chi phí quảng cáo (triệu VND) |
| `discount_pct` | float | Mức giảm giá trung bình (%) |
| `avg_rating` | float | Rating trung bình |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(weekly):
    ...
```

## Yêu cầu

- Mỗi metric một dòng: `visits`, `ad_spend_m`, `discount_pct`, `avg_rating`.
- `r` = hệ số tương quan Pearson với `revenue_m`, **3 chữ số**.
- `strength` theo |r| (chưa làm tròn): `'strong'` nếu ≥ 0.7, `'moderate'` nếu ≥ 0.4, ngược lại `'weak'`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `metric` | Metric |
| 2 | `r` | Pearson r với doanh thu |
| 3 | `strength` | Nhãn độ mạnh |

**Sắp xếp:** |r| từ mạnh nhất đến yếu nhất. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| metric | r | strength |
|---|---|---|
| visits | -0.678 | moderate |
| discount_pct | 0.627 | moderate |
| avg_rating | -0.475 | moderate |
| ad_spend_m | -0.223 | weak |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
