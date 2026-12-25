# CAC, LTV và thời gian hoàn vốn

> Chủ đề: **Bán lẻ online kiếm tiền thế nào** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Khách mới là một khoản đầu tư: Lumo Mart trả tiền hôm nay và thu lại dần trong các tháng sau. Hãy so bốn kênh sau sáu tháng kể từ khi có nhóm khách tháng 1.

## Dữ liệu

**`channels`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `channel` | str | Kênh |
| `marketing_cost` | int | Chi phí chiến dịch tháng 1 (VND) |
| `new_customers` | int | Số khách có được |

**`monthly_margin`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `channel` | str | Kênh |
| `month_no` | int | 1 đến 6, tháng thứ mấy sau khi có khách (dòng chưa sắp xếp) |
| `contribution` | int | Contribution margin của cả nhóm khách trong tháng đó (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(channels, monthly_margin):
    ...
```

## Yêu cầu

- `cac` = `marketing_cost` / `new_customers`, 0 chữ số.
- `ltv_6m` = contribution của sáu tháng / `new_customers`, 0 chữ số; `ltv_to_cac` = contribution sáu tháng / `marketing_cost`, 2 chữ số.
- `payback_month` = tháng đầu tiên mà contribution **cộng dồn** đạt `marketing_cost`; `NaN` nếu chưa đạt trong 6 tháng.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `cac` | Chi phí mỗi khách mới |
| 3 | `ltv_6m` | Giá trị sáu tháng mỗi khách |
| 4 | `ltv_to_cac` | Tỷ số giá trị trên chi phí |
| 5 | `payback_month` | Tháng hoàn vốn |

**Sắp xếp:** `channel` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| channel | cac | ltv_6m | ltv_to_cac | payback_month |
|---|---|---|---|---|
| Ads | 179000 | 346798 | 1.94 | 3 |
| Affiliate | 121000 | 303087 | 2.5 | 2 |
| Referral | 40000 | 243838 | 6.1 | 1 |
| TV | 209000 | 16437 | 0.08 |  |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
