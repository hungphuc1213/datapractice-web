# Kiểm định nhiều lần: hiệu chỉnh Bonferroni cho nhiều metric

> Chủ đề: **Kiểm định giả thuyết** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopHub** (hư cấu). Một thí nghiệm được kiểm tra trên nhiều metric, và PM tô đậm mọi p < 0.05. Khi kiểm định nhiều lần, một số kết quả sẽ “có ý nghĩa” do ngẫu nhiên. Hãy áp dụng hiệu chỉnh Bonferroni.

## Dữ liệu

**`tests`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `metric` | str | Metric được kiểm định trong thí nghiệm |
| `p_value` | float | p-value của kiểm định đó |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(tests):
    ...
```

## Yêu cầu

- Giữ `metric` và `p_value`; m = số dòng (số kiểm định).
- `significant_raw` = `'yes'` nếu p_value < 0.05.
- `significant_bonferroni` = `'yes'` nếu p_value < 0.05 / m.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `metric` | Metric |
| 2 | `p_value` | p-value |
| 3 | `significant_raw` | p < 0.05 |
| 4 | `significant_bonferroni` | p < 0.05 / m |

**Sắp xếp:** `p_value` tăng dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (8/8 dòng)

| metric | p_value | significant_raw | significant_bonferroni |
|---|---|---|---|
| pages_per_visit | 0.0029 | yes | yes |
| bounce_rate | 0.0086 | yes | no |
| aov | 0.0281 | yes | no |
| session_length | 0.1205 | no | no |
| conversion | 0.1799 | no | no |
| refund_rate | 0.6264 | no | no |
| search_use | 0.7566 | no | no |
| repeat_rate | 0.8367 | no | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
