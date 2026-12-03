# Sửa mẫu bị lệch bằng ước lượng phân tầng

> Chủ đề: **Chọn mẫu & ước lượng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **FoodNow** (hư cấu). Khảo sát tiếp cận số người ở một số thành phố nhiều hơn hẳn tỷ trọng khách hàng của họ, nên trung bình đơn giản bị lệch. Hãy đặt lại trọng số mean của từng thành phố theo tỷ trọng thật.

## Dữ liệu

**`responses`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `response_id` | int | Câu trả lời |
| `city` | str | Thành phố |
| `spend_k` | int | Chi tiêu tháng (nghìn VND) |

**`city_share`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `city` | str | Thành phố |
| `population_share` | float | Tỷ trọng trên toàn bộ khách hàng (tổng bằng 1) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(responses, city_share):
    ...
```

## Yêu cầu

- `simple_mean` = mean của mọi câu trả lời.
- `stratified_mean` = Σ (mean thành phố × population_share).
- `difference` = simple_mean − stratified_mean.
- Trả về **một dòng**, **2 chữ số**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `simple_mean` | Mean mẫu đơn giản |
| 2 | `stratified_mean` | Mean đặt trọng số theo tỷ trọng thành phố |
| 3 | `difference` | Độ lệch của mean đơn giản |

**Sắp xếp:** Một dòng. Thứ tự dòng không được chấm.

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| simple_mean | stratified_mean | difference |
|---|---|---|
| 213.56 | 236.83 | -23.27 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
