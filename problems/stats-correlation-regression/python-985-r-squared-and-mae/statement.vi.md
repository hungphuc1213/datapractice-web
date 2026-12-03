# Mô hình khớp đến đâu? R² và MAE của hồi quy tuyến tính

> Chủ đề: **Tương quan & hồi quy tuyến tính** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **AdNest** (hư cấu). Vùng nào cũng có một đường hồi quy, nhưng ở một số vùng các điểm nằm rải xa đường đó. Hãy báo cáo mỗi đường giải thích được bao nhiêu biến động và sai số điển hình của nó.

## Dữ liệu

**`campaigns`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `region` | str | Vùng |
| `budget_m` | float | Ngân sách chiến dịch (triệu VND) |
| `revenue_m` | float | Doanh thu (triệu VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(campaigns):
    ...
```

## Yêu cầu

- Mỗi `region` một dòng: ước lượng revenue_m = intercept + slope × budget_m bằng bình phương nhỏ nhất (`np.polyfit(x, y, 1)`).
- `slope` (**3 chữ số**), `intercept` (**2 chữ số**).
- `r_squared` = 1 − SS_res / SS_tot (**3 chữ số**); `mae` = mean |thực tế − dự báo| (**2 chữ số**).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | Vùng |
| 2 | `slope` | Doanh thu trên 1 đơn vị ngân sách |
| 3 | `intercept` | Hệ số chặn |
| 4 | `r_squared` | Tỷ lệ biến động được giải thích |
| 5 | `mae` | Sai số tuyệt đối trung bình |

**Sắp xếp:** `region` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| region | slope | intercept | r_squared | mae |
|---|---|---|---|---|
| Central | 4.076 | 33.44 | 0.822 | 20.39 |
| North | 3.587 | 151.39 | 0.959 | 8.29 |
| South | 4.124 | 70.61 | 0.903 | 13.96 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
