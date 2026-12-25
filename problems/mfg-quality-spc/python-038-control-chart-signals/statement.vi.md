# Control chart: tín hiệu hay nhiễu?

> Chủ đề: **Chất lượng và SPC** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Máy cưa cắt ống dài khoảng 50 mm. Mẫu 1 đến 20 thuộc giai đoạn đã biết là ổn định. Những mẫu nào sau đó cần xử lý?

## Dữ liệu

**`samples`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sample_no` | int | Số thứ tự theo thời gian (dòng chưa sắp xếp) |
| `length_mm` | float | Chiều dài đo được |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(samples):
    ...
```

## Yêu cầu

- Trung bình và độ lệch chuẩn (`ddof=1`) **chỉ** tính từ mẫu 1 đến 20. `low` và `high` = trung bình ∓ 3 độ lệch chuẩn, 3 chữ số.
- `run_length` = số mẫu liên tiếp, tính đến mẫu này, nằm cùng một phía của trung bình (đếm từ mẫu 1).
- `signal`: `outside limits` khi chiều dài nằm ngoài giới hạn chưa làm tròn; nếu không, `shift` khi `run_length` từ 8 trở lên.
- Chỉ trả về các mẫu sau số 20 có tín hiệu.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sample_no` | Mẫu |
| 2 | `length_mm` | Chiều dài |
| 3 | `low` | Giới hạn dưới |
| 4 | `high` | Giới hạn trên |
| 5 | `run_length` | Số mẫu cùng phía |
| 6 | `signal` | outside limits hoặc shift |

**Sắp xếp:** `sample_no`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| sample_no | length_mm | low | high | run_length | signal |
|---|---|---|---|---|---|
| 23 | 48.98 | 49.38 | 50.597 | 2 | outside limits |
| 32 | 50.25 | 49.38 | 50.597 | 8 | shift |
| 33 | 50.15 | 49.38 | 50.597 | 9 | shift |
| 34 | 50.15 | 49.38 | 50.597 | 10 | shift |
| 35 | 50.22 | 49.38 | 50.597 | 11 | shift |
| 36 | 50.18 | 49.38 | 50.597 | 12 | shift |
| 37 | 50.22 | 49.38 | 50.597 | 13 | shift |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
