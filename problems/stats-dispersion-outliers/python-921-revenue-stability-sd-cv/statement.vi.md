# Cửa hàng nào có doanh thu ổn định nhất?

> Chủ đề: **Độ phân tán & outlier** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**FreshMart** (hư cấu) có các cửa hàng quy mô rất khác nhau. Team tài chính muốn biết cửa hàng nào có doanh thu hằng ngày **ổn định** nhất. So độ lệch chuẩn là không công bằng khi mean khác nhau, nên cần thêm hệ số biến thiên (CV).

## Dữ liệu

**`daily_revenue`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `day` | datetime64 | Ngày bán |
| `store` | str | Cửa hàng |
| `revenue` | float | Doanh thu trong ngày (USD) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(daily_revenue):
    ...
```

## Yêu cầu

- Mỗi `store` một dòng.
- `sd_revenue` là độ lệch chuẩn **mẫu** (chia cho n − 1, mặc định của pandas).
- `cv_pct` = sd / mean × 100, tính từ giá trị chưa làm tròn.
- Làm tròn `mean_revenue`, `sd_revenue` và `cv_pct` **2 chữ số thập phân**; sắp `cv_pct` từ thấp đến cao (ổn định nhất lên đầu).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | Cửa hàng |
| 2 | `mean_revenue` | Doanh thu trung bình mỗi ngày, 2 chữ số |
| 3 | `sd_revenue` | Độ lệch chuẩn mẫu, 2 chữ số |
| 4 | `cv_pct` | Hệ số biến thiên (%), 2 chữ số |

**Sắp xếp:** `cv_pct` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| store | mean_revenue | sd_revenue | cv_pct |
|---|---|---|---|
| District 1 | 5197.45 | 927.39 | 17.84 |
| District 3 | 3288 | 782.83 | 23.81 |
| Binh Thanh | 6114.57 | 1548.67 | 25.33 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
