# Trung bình của trung bình: vì sao trung bình đơn giản bị sai lệch

> Chủ đề: **Xu hướng trung tâm** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **MartGo**, một chuỗi cửa hàng tiện lợi (hư cấu). Báo cáo tháng chỉ lưu AOV của từng cửa hàng. Một quản lý vùng lấy trung bình các AOV đó làm AOV của vùng, và con số trông cao bất thường: một cửa hàng flagship bán phần lớn số đơn với giỏ hàng nhỏ.

## Dữ liệu

**`store_month`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `region` | str | Vùng |
| `store` | str | Mã cửa hàng |
| `orders` | int | Số đơn trong tháng |
| `aov` | int | Giá trị đơn trung bình của cửa hàng (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(store_month):
    ...
```

## Yêu cầu

- Mỗi `region` một dòng.
- `true_aov` = tổng doanh thu / tổng số đơn của vùng, trong đó doanh thu một cửa hàng = `orders × aov`; làm tròn **0 chữ số**.
- `naive_aov` = trung bình cộng đơn giản các `aov` của cửa hàng (con số của quản lý), **0 chữ số**.
- `gap_pct` = (naive_aov − true_aov) / true_aov × 100, dùng giá trị chưa làm tròn, **2 chữ số**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `region` | Vùng |
| 2 | `true_aov` | AOV có trọng số theo số đơn |
| 3 | `naive_aov` | Trung bình các AOV cửa hàng |
| 4 | `gap_pct` | Con số sai lệch cao hơn bao nhiêu (%) |

**Sắp xếp:** `region` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| region | true_aov | naive_aov | gap_pct |
|---|---|---|---|
| North | 143135 | 218000 | 52.3 |
| South | 148198 | 222500 | 50.14 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
