# Tứ phân vị, IQR và hàng rào Tukey theo thành phố

> Chủ đề: **Độ phân tán & outlier** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ZipRide**, một dịch vụ giao hàng trong ngày (hư cấu). Trước khi làm cảnh báo outlier, trưởng vận hành muốn ghi lại các con số của box plot ở từng thành phố.

## Dữ liệu

**`deliveries`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `parcel_id` | int | Mã kiện |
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
- `q1`, `q3` = phân vị 25 và 75 của `minutes` theo cách mặc định của pandas (linear), **2 chữ số**.
- `iqr` = q3 − q1; `lower_fence` = q1 − 1.5 × iqr; `upper_fence` = q3 + 1.5 × iqr (đều **2 chữ số**, tính từ giá trị chưa làm tròn).
- `outliers` = số kiện nhỏ hơn hẳn hàng rào dưới hoặc lớn hơn hẳn hàng rào trên.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố |
| 2 | `q1` | Phân vị 25 |
| 3 | `q3` | Phân vị 75 |
| 4 | `iqr` | Khoảng tứ phân vị |
| 5 | `lower_fence` | Q1 − 1.5 IQR |
| 6 | `upper_fence` | Q3 + 1.5 IQR |
| 7 | `outliers` | Số kiện nằm ngoài hàng rào |

**Sắp xếp:** `city` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| city | q1 | q3 | iqr | lower_fence | upper_fence | outliers |
|---|---|---|---|---|---|---|
| HCMC | 36 | 41 | 5 | 28.5 | 48.5 | 2 |
| Hanoi | 26.75 | 39.25 | 12.5 | 8 | 58 | 2 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
