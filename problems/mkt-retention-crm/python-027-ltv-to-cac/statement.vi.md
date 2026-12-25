# LTV trên CAC theo kênh

> Chủ đề: **Giữ chân khách hàng và CRM** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Mira Beauty**, một shop mỹ phẩm online (hư cấu). Khách rẻ nhất chưa chắc là khách tốt nhất. Hãy so chi phí có được một khách với lãi đóng góp của mười hai tháng đầu.

## Dữ liệu

**`channel_cost`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `channel` | str | Kênh |
| `acquisition_cost` | int | Chi phí để có toàn bộ khách của kênh (VND) |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | int | Khách hàng; ai cũng có đơn ở tháng 1 |
| `channel` | str | Kênh của khách |
| `month_no` | int | Tháng thứ mấy tính từ lần mua đầu, 1 đến 12 |
| `contribution` | int | Lãi đóng góp của đơn (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(channel_cost, orders):
    ...
```

## Yêu cầu

- `cac` = chi phí thu hút / **số khách**, `ltv_12m` = lãi đóng góp cả 12 tháng / số khách, 0 chữ số.
- `ltv_to_cac` = tổng lãi đóng góp / chi phí thu hút, 2 chữ số.
- `paid_by_first_order` = `yes` khi chỉ riêng lãi đóng góp của tháng 1 đã bù được chi phí thu hút.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `customers` | Số khách |
| 3 | `cac` | Chi phí mỗi khách |
| 4 | `ltv_12m` | Giá trị 12 tháng |
| 5 | `ltv_to_cac` | Giá trị / chi phí |
| 6 | `paid_by_first_order` | yes hoặc no |

**Sắp xếp:** `channel` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| channel | customers | cac | ltv_12m | ltv_to_cac | paid_by_first_order |
|---|---|---|---|---|---|
| Ads | 15 | 160000 | 268000 | 1.68 | no |
| Friends | 15 | 40000 | 405333 | 10.13 | yes |
| Marketplace | 18 | 90000 | 197222 | 2.19 | no |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
