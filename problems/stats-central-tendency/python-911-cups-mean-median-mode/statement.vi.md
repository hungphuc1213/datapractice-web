# Số ly mỗi ngày: mean, median và mode

> Chủ đề: **Xu hướng trung tâm** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **BeanBox**, một chuỗi kiosk cà phê (hư cấu) ở TP.HCM. `daily_sales` có mỗi kiosk mỗi ngày một dòng. Trước khi lên kế hoạch nhập hàng, team vận hành muốn biết ba thước đo của một ngày điển hình ở từng kiosk.

## Dữ liệu

**`daily_sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `day` | datetime64 | Ngày bán |
| `store` | str | Tên kiosk |
| `cups` | int | Số ly bán trong ngày |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(daily_sales):
    ...
```

## Yêu cầu

- Mỗi `store` một dòng.
- `mean_cups` = số ly trung bình mỗi ngày, làm tròn **2 chữ số thập phân**.
- `median_cups` = trung vị số ly mỗi ngày (số ngày chẵn thì là trung bình của hai giá trị ở giữa).
- `mode_cups` = giá trị xuất hiện nhiều nhất; nếu nhiều giá trị bằng số lần, lấy giá trị **nhỏ nhất**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `store` | Kiosk |
| 2 | `mean_cups` | Số ly trung bình, 2 chữ số thập phân |
| 3 | `median_cups` | Trung vị số ly mỗi ngày |
| 4 | `mode_cups` | Giá trị phổ biến nhất (bằng nhau thì lấy nhỏ nhất) |

**Sắp xếp:** `store` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| store | mean_cups | median_cups | mode_cups |
|---|---|---|---|
| Ben Thanh | 22.75 | 22 | 22 |
| Phu My Hung | 35 | 36 | 36 |
| Thao Dien | 27.62 | 27 | 26 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
