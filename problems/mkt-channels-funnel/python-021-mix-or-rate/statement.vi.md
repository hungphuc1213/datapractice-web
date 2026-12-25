# Conversion giảm, hay cơ cấu khách thay đổi?

> Chủ đề: **Kênh marketing và phễu chuyển đổi** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Conversion của shop giảm. Team web nghi có bug. Team marketing vừa mua rất nhiều traffic mobile. Hãy chia mức thay đổi cho hai cách giải thích.

## Dữ liệu

**`visits`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `period` | str | `before` hoặc `after` |
| `device` | str | Thiết bị |
| `visits` | int | Lượt ghé thăm |
| `orders` | int | Số đơn |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(visits):
    ...
```

## Yêu cầu

- Tỷ trọng = lượt ghé của thiết bị / lượt ghé của mọi thiết bị trong cùng kỳ. CVR = số đơn / lượt ghé.
- `mix_effect` = (tỷ trọng sau − tỷ trọng trước) × (CVR trước − CVR **tổng** trước).
- `rate_effect` = tỷ trọng **sau** × (CVR sau − CVR trước).
- Mọi giá trị tính theo điểm phần trăm, 3 chữ số. Cộng qua các thiết bị, hai phần bằng đúng thay đổi của CVR tổng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `device` | Thiết bị |
| 2 | `cvr_before_pct` | Conversion trước |
| 3 | `cvr_after_pct` | Conversion sau |
| 4 | `mix_effect` | Phần do cơ cấu |
| 5 | `rate_effect` | Phần do tỷ lệ |

**Sắp xếp:** `device` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| device | cvr_before_pct | cvr_after_pct | mix_effect | rate_effect |
|---|---|---|---|---|
| Desktop | 3.992 | 4.473 | -0.295 | 0.122 |
| Mobile | 1.524 | 1.38 | -0.503 | -0.096 |
| Tablet | 2.639 | 2.302 | 0.013 | -0.027 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
