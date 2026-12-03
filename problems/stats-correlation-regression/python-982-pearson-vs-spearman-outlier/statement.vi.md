# Pearson hay Spearman khi dữ liệu có outlier

> Chủ đề: **Tương quan & hồi quy tuyến tính** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Một cửa hàng **FreshMart** (hư cấu) trong sân bay có doanh thu gấp nhiều lần các cửa hàng khác dù ít nhân viên. Hãy so hệ số Pearson r với tương quan hạng Spearman giữa `staff` và `revenue`.

## Dữ liệu

**`stores`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store_id` | int | Mã cửa hàng |
| `staff` | int | Số nhân viên (nhiều cửa hàng trùng giá trị) |
| `revenue` | float | Doanh thu tháng (triệu đồng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(stores):
    ...
```

## Yêu cầu

- Hai dòng: `method` = `'pearson'` rồi `'spearman'`, kèm hệ số tương quan `r` giữa `staff` và `revenue`.
- Spearman = tương quan Pearson trên hạng, trong đó các giá trị bằng nhau nhận hạng **trung bình** (`x.rank().corr(y.rank())` làm đúng như vậy: `rank()` mặc định cho hạng trung bình).
- Làm tròn `r` **4 chữ số thập phân**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `method` | `pearson` hoặc `spearman` |
| 2 | `r` | Hệ số tương quan, 4 chữ số |

**Sắp xếp:** `pearson` rồi `spearman`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (2/2 dòng)

| method | r |
|---|---|
| pearson | 0.0659 |
| spearman | 0.7854 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
