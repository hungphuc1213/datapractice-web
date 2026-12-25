# ROAS không phải lợi nhuận

> Chủ đề: **Kênh marketing và phễu chuyển đổi** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Quảng cáo hàng outlet có ROAS trên 5 và team muốn tăng gấp đôi. Sản phẩm outlet chỉ có biên lãi 12%.

## Dữ liệu

**`campaigns`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `campaign` | str | Chiến dịch |
| `spend` | int | Chi phí quảng cáo (VND) |
| `revenue` | int | Doanh thu (VND) |
| `margin_pct` | int | Biên lãi sản phẩm trước quảng cáo, theo % |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(campaigns):
    ...
```

## Yêu cầu

- `roas` = doanh thu / chi phí và `break_even_roas` = 100 / `margin_pct`, 2 chữ số.
- `profit` = doanh thu × biên lãi − chi phí, 0 chữ số.
- `decision` = `Scale` khi lợi nhuận trên 0, ngược lại `Fix or stop`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `campaign` | Chiến dịch |
| 2 | `roas` | Doanh thu trên chi phí quảng cáo |
| 3 | `break_even_roas` | ROAS cần có để hòa vốn |
| 4 | `profit` | Lợi nhuận sau quảng cáo |
| 5 | `decision` | Scale hoặc Fix or stop |

**Sắp xếp:** `profit` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| campaign | roas | break_even_roas | profit | decision |
|---|---|---|---|---|
| Newsletter | 9.68 | 2.5 | 158068684 | Scale |
| Search | 4.56 | 3.33 | 20974284 | Scale |
| Influencer | 2.62 | 2.22 | 6123210 | Scale |
| Video | 2.27 | 3.33 | -10860937 | Fix or stop |
| Outlet ads | 4.99 | 8.33 | -13639944 | Fix or stop |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
