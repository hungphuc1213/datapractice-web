# Chỉnh tâm hay thay máy?

> Chủ đề: **Chất lượng và SPC** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Bốn máy tiện làm cùng một loại trục. Có máy chính xác nhưng chỉnh lệch, có máy đơn giản là dao động quá nhiều. Trường hợp đầu tốn mười phút, trường hợp sau tốn một máy mới.

## Dữ liệu

**`measurements`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `machine` | str | Máy |
| `diameter_mm` | float | Đường kính |

**`spec`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `part` | str | Chi tiết |
| `lower_spec` | float | Giới hạn dưới theo yêu cầu |
| `upper_spec` | float | Giới hạn trên theo yêu cầu |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(measurements, spec):
    ...
```

## Yêu cầu

- `cp` = (trên − dưới) / (6 × độ lệch chuẩn), `cpk` = khoảng cách **nhỏ hơn** từ trung bình đến một giới hạn / (3 × độ lệch chuẩn). Độ lệch chuẩn mẫu (`ddof=1`).
- `advice`: `cpk` ≥ 1,33 → `Capable`; nếu không, `cp` ≥ 1,33 → `Centre the process`; còn lại `Reduce the variation`. Kết luận bằng giá trị chưa làm tròn.
- `mean` và `std` 3 chữ số, `cp` và `cpk` 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `machine` | Máy |
| 2 | `mean` | Trung bình |
| 3 | `std` | Độ lệch chuẩn |
| 4 | `cp` | Năng lực tiềm năng |
| 5 | `cpk` | Năng lực thực tế |
| 6 | `advice` | Việc cần làm |

**Sắp xếp:** `machine` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| machine | mean | std | cp | cpk | advice |
|---|---|---|---|---|---|
| Lathe 1 | 20 | 0.113 | 1.77 | 1.77 | Capable |
| Lathe 2 | 20.352 | 0.073 | 2.73 | 1.13 | Centre the process |
| Lathe 3 | 20.03 | 0.197 | 1.02 | 0.97 | Reduce the variation |
| Lathe 4 | 19.747 | 0.101 | 1.99 | 1.15 | Centre the process |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
