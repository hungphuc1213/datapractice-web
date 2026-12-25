# Báo cáo khoảng tin cậy, đừng chỉ báo người thắng

> Chủ đề: **Thử nghiệm marketing** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Bốn thử nghiệm đã kết thúc. Các product manager muốn biết bên nào thắng. Hãy cho họ biết cả mức độ chắc chắn.

## Dữ liệu

**`results`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `experiment` | str | Thử nghiệm |
| `variant` | str | `A` hoặc `B` |
| `visitors` | int | Số khách |
| `buyers` | int | Số khách có mua |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(results):
    ...
```

## Yêu cầu

- `diff_points` = (tỷ lệ B − tỷ lệ A) theo điểm phần trăm.
- Sai số chuẩn = √(pA(1 − pA)/nA + pB(1 − pB)/nB). `low` và `high` = chênh lệch ∓ 1,96 × sai số chuẩn, theo điểm phần trăm.
- `verdict`: `B better` khi `low` > 0, `B worse` khi `high` < 0, còn lại `Not proven`. Kết luận trước khi làm tròn; làm tròn 2 chữ số.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `experiment` | Thử nghiệm |
| 2 | `diff_points` | Chênh lệch |
| 3 | `low` | Đầu dưới |
| 4 | `high` | Đầu trên |
| 5 | `verdict` | B better, B worse hoặc Not proven |

**Sắp xếp:** `experiment` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| experiment | diff_points | low | high | verdict |
|---|---|---|---|---|
| Free gift | 1.17 | 0.56 | 1.78 | B better |
| Long form | -1.61 | -2.36 | -0.85 | B worse |
| New photo | -0.02 | -0.95 | 0.91 | Not proven |
| Red button | 0.55 | -0.59 | 1.69 | Not proven |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
