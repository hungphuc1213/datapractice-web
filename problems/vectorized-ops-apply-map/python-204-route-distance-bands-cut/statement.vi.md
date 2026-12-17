# Phân nhóm tuyến bay theo khoảng cách (cut)

> Chủ đề: **Tính toán cột & logic điều kiện** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **SkyRoute**, một hãng hàng không (hư cấu) khai thác đường bay nội địa và quốc tế từ Việt Nam. `flights` có mỗi chuyến bay một dòng và `routes` mô tả từng đường bay. Bộ phận hoạch định mạng bay nhóm các đường bay theo quãng đường.

Bài này chỉ dùng bảng `routes`.

## Dữ liệu

**`routes`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `route_code` | str | Mã đường bay (duy nhất), ví dụ `'HAN-SGN'` |
| `origin` | str | Mã sân bay đi |
| `destination` | str | Mã sân bay đến |
| `distance_km` | int | Khoảng cách (km) |
| `region` | str | `'Domestic'` hoặc `'International'` |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(routes):
    ...
```

## Yêu cầu

- `band`: `'Short'` khi `distance_km < 800`, `'Medium'` khi `800 <= distance_km < 2000`, `'Long'` khi `distance_km >= 2000` (lấy cận dưới, không lấy cận trên).
- Trả về mọi đường bay với `route_code`, `distance_km`, `band` (dạng văn bản).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `route_code` | Đường bay |
| 2 | `distance_km` | Quãng đường (km) |
| 3 | `band` | 'Short' / 'Medium' / 'Long' |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (10/10 dòng)

| route_code | distance_km | band |
|---|---|---|
| HAN-SGN | 1160 | Medium |
| SGN-DAD | 610 | Short |
| HAN-DAD | 630 | Short |
| SGN-PQC | 300 | Short |
| HAN-BKK | 980 | Medium |
| SGN-SIN | 1090 | Medium |
| HAN-ICN | 2730 | Long |
| SGN-NRT | 4310 | Long |
| DAD-ICN | 2950 | Long |
| HAN-VCA | 800 | Medium |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
