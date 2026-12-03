# Kiểm định t cặp: bố cục cửa hàng mới có làm tăng giá trị giỏ hàng không?

> Chủ đề: **Kiểm định giả thuyết** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **MartGo** (hư cấu). Cùng các cửa hàng được đo trước và sau khi đổi bố cục. Cửa hàng lớn luôn có giỏ hàng lớn hơn, nên hãy so mỗi cửa hàng **với chính nó**: kiểm định cặp trên các chênh lệch.

## Dữ liệu

**`store_baskets`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `store` | str | Cửa hàng |
| `basket_before_k` | float | Giỏ hàng trung bình trước (nghìn VND) |
| `basket_after_k` | float | Giỏ hàng trung bình sau (nghìn VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(store_baskets):
    ...
```

## Yêu cầu

- d = basket_after_k − basket_before_k cho từng cửa hàng; n = số cửa hàng.
- `mean_diff` = mean của d (**2 chữ số**); `t_stat` = mean(d) / (s_d / √n) với `ddof=1` (**3 chữ số**); `df` = n − 1.
- `critical_value` = giá trị t hai phía 5% ứng với df: 5 → 2.571, 6 → 2.447, 7 → 2.365, 8 → 2.306, 9 → 2.262, 10 → 2.228, 11 → 2.201, 12 → 2.179, 13 → 2.16, 14 → 2.145, 15 → 2.131, 16 → 2.12, 17 → 2.11, 18 → 2.101, 19 → 2.093.
- `significant` = `'yes'` nếu |t_stat| > critical_value, ngược lại `'no'`. Trả về **một dòng**.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `mean_diff` | Mean của sau − trước |
| 2 | `t_stat` | t cặp |
| 3 | `df` | Bậc tự do |
| 4 | `critical_value` | Giá trị tới hạn 5% |
| 5 | `significant` | 'yes' hoặc 'no' |

**Sắp xếp:** Một dòng. Thứ tự dòng không được chấm.

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| mean_diff | t_stat | df | critical_value | significant |
|---|---|---|---|---|
| 3.76 | 1.021 | 11 | 2.201 | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
