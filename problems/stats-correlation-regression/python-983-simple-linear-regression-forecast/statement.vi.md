# Hồi quy tuyến tính đơn: doanh thu theo ngân sách marketing

> Chủ đề: **Tương quan & hồi quy tuyến tính** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**LearnLoop** (hư cấu) muốn một mô hình đầu tiên, đơn giản: doanh thu = hệ số chặn + độ dốc × ngân sách, ước lượng bằng bình phương tối thiểu trên các tháng đã qua, rồi dự báo cho ngân sách dự kiến tháng tới.

## Dữ liệu

**`monthly`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | datetime64 | Tháng |
| `budget` | float | Ngân sách marketing (triệu đồng) |
| `revenue` | float | Doanh thu (triệu đồng) |

**`plan`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `next_budget` | float | Ngân sách dự kiến tháng tới (một dòng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(monthly, plan):
    ...
```

## Yêu cầu

- x = `budget`, y = `revenue`. slope = cov(x, y) / var(x); intercept = mean(y) − slope × mean(x).
- `r_squared` = (hệ số Pearson r giữa x và y)².
- `forecast` = intercept + slope × `plan.next_budget` (slope và intercept chưa làm tròn).
- Làm tròn `slope` và `r_squared` **4**, `intercept` và `forecast` **2** chữ số thập phân. Trả về một dòng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `slope` | Doanh thu tăng thêm cho mỗi triệu ngân sách, 4 chữ số |
| 2 | `intercept` | Doanh thu khi ngân sách bằng 0, 2 chữ số |
| 3 | `r_squared` | Tỷ lệ biến động doanh thu được giải thích, 4 chữ số |
| 4 | `forecast` | Doanh thu dự báo tháng tới, 2 chữ số |

**Sắp xếp:** một dòng. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| slope | intercept | r_squared | forecast |
|---|---|---|---|
| 4.1615 | 283.48 | 0.9324 | 1691.7 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
