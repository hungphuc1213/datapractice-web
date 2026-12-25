# Lợi nhuận trên mỗi giờ phòng mổ

> Chủ đề: **Thanh toán bảo hiểm và doanh thu** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Bệnh viện Lam Giang**, một bệnh viện đa khoa (hư cấu). Phòng mổ là điểm nghẽn của các ca phẫu thuật theo kế hoạch. Ban quản lý muốn tăng mổ cột sống vì mỗi ca lãi nhiều nhất. Hãy đối chiếu với thời gian mà nó chiếm. (Ca cấp cứu và ưu tiên y khoa được xếp riêng, không nằm trong dữ liệu này.)

## Dữ liệu

**`procedures`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `procedure` | str | Loại phẫu thuật theo kế hoạch |
| `payment` | int | Tiền thu mỗi ca (nghìn VND) |
| `variable_cost` | int | Vật tư cấy ghép, thuốc và vật liệu mỗi ca (nghìn VND) |
| `theatre_min` | int | Số phút trong phòng mổ |
| `waiting_patients` | int | Số bệnh nhân trong danh sách chờ |

**`theatre`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `hours_available` | int | Số giờ phòng mổ cho phẫu thuật theo kế hoạch |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(procedures, theatre):
    ...
```

## Yêu cầu

- `margin` = tiền thu − chi phí biến đổi mỗi ca. `margin_per_hour` = margin / (số phút / 60), 0 chữ số.
- Lấp đầy số giờ có sẵn theo thứ tự lợi nhuận mỗi giờ chưa làm tròn, từ cao xuống thấp. Mỗi loại nhận số ca **nguyên** nhiều nhất mà danh sách chờ và số phút còn lại cho phép. Loại không xếp vừa thì nhận 0 ca, và vẫn xét tiếp loại sau.
- `total_margin` = số ca × margin.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `procedure` | Loại phẫu thuật |
| 2 | `margin` | Lợi nhuận mỗi ca |
| 3 | `margin_per_hour` | Lợi nhuận mỗi giờ phòng mổ |
| 4 | `cases` | Số ca xếp được |
| 5 | `total_margin` | Tổng lợi nhuận |

**Sắp xếp:** `margin_per_hour` giảm dần, rồi `procedure`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| procedure | margin | margin_per_hour | cases | total_margin |
|---|---|---|---|---|
| Cataract | 5988 | 11976 | 53 | 317364 |
| Knee arthroscopy | 11688 | 11688 | 50 | 584400 |
| Spine surgery | 41361 | 10340 | 8 | 330888 |
| Hip replacement | 24726 | 9890 | 1 | 24726 |
| Hernia | 7502 | 6002 | 0 | 0 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
