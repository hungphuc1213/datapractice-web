# Thử nghiệm giá cao hơn

> Chủ đề: **Hiệu quả tăng trưởng và định giá** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Product Analyst tại **Nodara**, một ứng dụng quản lý dự án bán theo thuê bao (hư cấu). Phiên bản B hiển thị giá cao hơn. Ít người mua hơn, chẳng có gì lạ. Câu hỏi là mỗi khách ghé thăm có mang về nhiều tiền hơn không, và chênh lệch đó có thể chỉ do may rủi không.

## Dữ liệu

**`price_tests`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product` | str | Sản phẩm |
| `variant` | str | `A` = giá cũ, `B` = giá mới |
| `price` | int | Giá mỗi tháng (nghìn VND) |
| `visitors` | int | Số khách ghé thăm |
| `buyers` | int | Số người mua |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(price_tests):
    ...
```

## Yêu cầu

- Doanh thu trên mỗi khách ghé thăm (`rpv`) = số người mua / số khách ghé thăm × giá.
- `difference` = rpv của B − rpv của A.
- Khoảng tin cậy 95%: difference ± 1,96 × √(SE²_A + SE²_B), với SE² = giá² × p × (1 − p) / visitors và p = buyers / visitors.
- `decision`: `low` trên 0 → `Use the new price`; `high` dưới 0 → `Keep the old price`; còn lại `Not clear yet`. Mọi số lấy 3 chữ số thập phân.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product` | Sản phẩm |
| 2 | `rpv_a` | Doanh thu mỗi khách ghé thăm, giá cũ |
| 3 | `rpv_b` | Doanh thu mỗi khách ghé thăm, giá mới |
| 4 | `difference` | B − A |
| 5 | `low` | Đầu dưới khoảng tin cậy |
| 6 | `high` | Đầu trên khoảng tin cậy |
| 7 | `decision` | Quyết định |

**Sắp xếp:** `product`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| product | rpv_a | rpv_b | difference | low | high | decision |
|---|---|---|---|---|---|---|
| Add-on | 1.167 | 1.645 | 0.478 | 0.311 | 0.644 | Use the new price |
| Business plan | 7.482 | 5.509 | -1.973 | -3.25 | -0.695 | Keep the old price |
| Starter plan | 3.998 | 4.023 | 0.025 | -0.374 | 0.424 | Not clear yet |
| Team plan | 6.501 | 7.288 | 0.787 | -0.084 | 1.659 | Not clear yet |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
