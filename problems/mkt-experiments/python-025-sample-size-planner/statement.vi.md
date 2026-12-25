# Lên kế hoạch thử nghiệm trước khi chạy

> Chủ đề: **Thử nghiệm marketing** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Bốn ý tưởng đang chờ. Với vài ý tưởng, shop đơn giản là không đủ khách. Hãy tìm ra điều đó trước khi bắt tay làm.

## Dữ liệu

**`plans`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `experiment` | str | Thử nghiệm |
| `base_rate_pct` | float | Conversion hiện tại, theo % |
| `min_effect_points` | float | Tác động nhỏ nhất đáng phát hiện, theo điểm phần trăm |
| `visitors_per_day` | int | Số khách mỗi ngày, cả hai nhóm |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(plans):
    ...
```

## Yêu cầu

- `visitors_per_group` = 16 × p × (1 − p) / tác động², với p và tác động ở dạng **số thập phân** (3% = 0,03), làm tròn **lên**.
- `days_needed` = số ngày để **cả hai** nhóm đủ người, làm tròn lên, và **ít nhất 14** (đủ hai tuần).
- `feasible` = `yes` khi cần tối đa 42 ngày.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `experiment` | Thử nghiệm |
| 2 | `visitors_per_group` | Số khách mỗi nhóm |
| 3 | `days_needed` | Thời lượng tính bằng ngày |
| 4 | `feasible` | yes hoặc no |

**Sắp xếp:** `experiment` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| experiment | visitors_per_group | days_needed | feasible |
|---|---|---|---|
| Checkout text | 14992 | 14 | yes |
| Free gift | 7022 | 14 | yes |
| Homepage banner | 74556 | 100 | no |
| Product video | 4260 | 14 | yes |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
