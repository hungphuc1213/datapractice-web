# AOV có trọng số theo kênh

> Chủ đề: **Xu hướng trung tâm** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**ShopSphere** (hư cấu) báo cáo mỗi kênh mỗi tháng một giá trị đơn trung bình (AOV) trong `channel_months`. Một quản lý lấy trung bình các AOV theo tháng và ra con số không khớp với bộ phận tài chính. Hãy đưa ra cả trung bình đơn giản lẫn AOV có trọng số theo số đơn cho từng kênh.

## Dữ liệu

**`channel_months`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | datetime64 | Ngày đầu tháng |
| `channel` | str | Kênh bán |
| `orders` | int | Số đơn trong tháng |
| `aov` | float | Giá trị đơn trung bình của tháng (nghìn đồng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(channel_months):
    ...
```

## Yêu cầu

- Mỗi `channel` một dòng.
- `simple_avg_aov` = trung bình cộng các giá trị `aov` theo tháng, làm tròn **2 chữ số thập phân**.
- `weighted_aov` = tổng doanh thu / tổng số đơn = `sum(orders × aov) / sum(orders)`, làm tròn **2 chữ số thập phân**.
- Sắp theo `weighted_aov` từ cao xuống thấp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `simple_avg_aov` | Trung bình AOV các tháng, 2 chữ số thập phân |
| 3 | `weighted_aov` | AOV có trọng số theo số đơn, 2 chữ số thập phân |

**Sắp xếp:** `weighted_aov` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| channel | simple_avg_aov | weighted_aov |
|---|---|---|
| Web | 308.9 | 322.06 |
| App | 325.06 | 321.75 |
| Marketplace | 300.53 | 283.58 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
