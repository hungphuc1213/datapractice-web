# Binomial: xác suất đạt chỉ tiêu chuyển đổi

> Chủ đề: **Biến ngẫu nhiên & phân phối thường gặp** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **ShopNest** (hư cấu). Mỗi chiến dịch đưa một số ít lượt truy cập về trang sản phẩm cao cấp. Growth lead hỏi với từng chiến dịch: khả năng có ít nhất `target` người mua là bao nhiêu, nếu mỗi lượt chuyển đổi độc lập với xác suất `conv_rate`?

## Dữ liệu

**`campaigns`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `campaign` | str | Chiến dịch |
| `visits` | int | Số lượt truy cập được đưa về trang (n) |
| `conv_rate` | float | Xác suất chuyển đổi của một lượt (p) |
| `target` | int | Số chuyển đổi tối thiểu team cần (k) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(campaigns):
    ...
```

## Yêu cầu

- Số chuyển đổi X ~ Binomial(n = visits, p = conv_rate).
- `expected_conversions` = n × p, **2 chữ số**.
- `p_at_least_target` = P(X ≥ target) = 1 − Σ_{i < target} C(n, i) p^i (1 − p)^(n − i), **4 chữ số**. Dùng `math.comb`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `campaign` | Chiến dịch |
| 2 | `expected_conversions` | n × p |
| 3 | `p_at_least_target` | P(X ≥ target) |

**Sắp xếp:** `p_at_least_target` cao → thấp, rồi `campaign` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| campaign | expected_conversions | p_at_least_target |
|---|---|---|
| Livestream | 6 | 0.8773 |
| Flash sale | 1.5 | 0.1841 |
| Retargeting | 1.5 | 0.1841 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
