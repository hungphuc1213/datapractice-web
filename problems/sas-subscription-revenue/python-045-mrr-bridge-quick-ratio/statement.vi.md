# Cầu MRR và quick ratio

> Chủ đề: **Doanh thu thuê bao và MRR** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Biến động của sáu tháng đã có sẵn. Hãy cộng dồn MRR từ tháng này sang tháng khác và cho biết mỗi đồng mất đi thì thu về được bao nhiêu.

## Dữ liệu

**`movements`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | datetime64 | Tháng |
| `type` | str | new, reactivation, expansion, contraction hoặc churn |
| `amount` | int | Số tiền, luôn dương (nghìn VND) |

**`opening`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `month` | datetime64 | Tháng đầu tiên |
| `mrr` | int | MRR đầu tháng đó (nghìn VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(movements, opening):
    ...
```

## Yêu cầu

- `gained` = new + reactivation + expansion, `lost` = contraction + churn. Loại không có dòng nào tính là 0.
- `closing_mrr` = đầu kỳ + gained − lost, và trở thành MRR đầu kỳ của tháng sau.
- `growth_pct` = mức thay đổi MRR trong tháng theo %, 1 chữ số.
- `quick_ratio` = gained / lost, 2 chữ số, `NaN` khi không mất gì.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month` | Tháng |
| 2 | `opening_mrr` | MRR đầu tháng |
| 3 | `gained` | MRR thu thêm |
| 4 | `lost` | MRR mất đi |
| 5 | `closing_mrr` | MRR cuối tháng |
| 6 | `growth_pct` | Tăng trưởng trong tháng |
| 7 | `quick_ratio` | Thu thêm / mất đi |

**Sắp xếp:** `month`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (6/6 dòng)

| month | opening_mrr | gained | lost | closing_mrr | growth_pct | quick_ratio |
|---|---|---|---|---|---|---|
| 2026-01-01 | 56800 | 27300 | 16700 | 67400 | 18.7 | 1.63 |
| 2026-02-01 | 67400 | 20600 | 10400 | 77600 | 15.1 | 1.98 |
| 2026-03-01 | 77600 | 16300 | 5600 | 88300 | 13.8 | 2.91 |
| 2026-04-01 | 88300 | 23200 | 0 | 111500 | 26.3 |  |
| 2026-05-01 | 111500 | 14400 | 3300 | 122600 | 10 | 4.36 |
| 2026-06-01 | 122600 | 29800 | 5100 | 147300 | 20.1 | 5.84 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
