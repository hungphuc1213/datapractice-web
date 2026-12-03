# Range, SD mẫu và SD tổng thể của doanh số ngày

> Chủ đề: **Độ phân tán & outlier** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FreshBox** (hư cấu). Đợt thử nghiệm chỉ chạy vài ngày cho mỗi sản phẩm, nên team kế hoạch hỏi doanh số ngày phân tán đến mức nào, và vì sao pandas và NumPy cho ra hai độ lệch chuẩn khác nhau.

## Dữ liệu

**`daily_units`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product` | str | Sản phẩm |
| `day` | int | Số thứ tự ngày |
| `units` | int | Số lượng bán |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(daily_units):
    ...
```

## Yêu cầu

- Mỗi `product` một dòng.
- `range_units` = max − min của `units`.
- `sample_sd` = độ lệch chuẩn với mẫu số **n − 1** (`ddof=1`, mặc định của pandas); **2 chữ số**.
- `population_sd` = độ lệch chuẩn với mẫu số **n** (`ddof=0`, mặc định của NumPy); **2 chữ số**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product` | Sản phẩm |
| 2 | `range_units` | Max − min |
| 3 | `sample_sd` | SD với n − 1 |
| 4 | `population_sd` | SD với n |

**Sắp xếp:** `product` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| product | range_units | sample_sd | population_sd |
|---|---|---|---|
| Coffee | 13 | 4.72 | 4.31 |
| Juice | 67 | 24.07 | 21.97 |
| Tea | 69 | 20.11 | 18.81 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
