# Phân tích ABC danh mục hàng

> Chủ đề: **Danh mục hàng và tồn kho** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Lumo Mart**, một marketplace online (hư cấu). Kho chỉ kiểm đếm được vài sản phẩm mỗi ngày. Phân tích ABC cho biết nên bắt đầu từ đâu: một nhóm nhỏ sản phẩm thường mang lại phần lớn doanh thu.

## Dữ liệu

**`sales`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | str | Sản phẩm; mỗi sản phẩm có nhiều dòng |
| `revenue` | int | Doanh thu của dòng (VND) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(sales):
    ...
```

## Yêu cầu

- Mỗi `sku` một dòng với tổng `revenue`, từ lớn đến nhỏ.
- `cum_share_pct` = tỷ trọng doanh thu cộng dồn, tính cả sản phẩm này, 2 chữ số.
- `abc_class` xét tỷ trọng cộng dồn **trước** sản phẩm này: dưới 80 → `A`, dưới 95 → `B`, còn lại `C`. Vì vậy sản phẩm vượt qua mốc 80% vẫn thuộc nhóm A.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | Sản phẩm |
| 2 | `revenue` | Tổng doanh thu |
| 3 | `cum_share_pct` | Tỷ trọng cộng dồn (%) |
| 4 | `abc_class` | A, B hoặc C |

**Sắp xếp:** `revenue` giảm dần, rồi `sku` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (10/12 dòng)

| sku | revenue | cum_share_pct | abc_class |
|---|---|---|---|
| P07 | 22620000 | 42.48 | A |
| P14 | 8470000 | 58.38 | A |
| P04 | 6230000 | 70.08 | A |
| P21 | 4340000 | 78.23 | A |
| P28 | 2660000 | 83.23 | A |
| P11 | 1830000 | 86.67 | B |
| P15 | 1760000 | 89.97 | B |
| P22 | 1390000 | 92.58 | B |
| P08 | 1360000 | 95.14 | B |
| P25 | 1280000 | 97.54 | C |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
