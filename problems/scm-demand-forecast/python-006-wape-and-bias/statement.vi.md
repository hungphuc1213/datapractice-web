# Dự báo có tốt không? WAPE và bias

> Chủ đề: **Dự báo nhu cầu** · Độ khó: **khó** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là Data Analyst tại **Vela Express**, một công ty logistics (hư cấu). Một planner vừa mua công cụ dự báo. Trước khi tin, hãy so nó với một cách miễn phí: naive forecast, tức lặp lại lượng bán của tháng trước.

## Dữ liệu

**`forecasts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | str | Sản phẩm |
| `month` | datetime64 | Tháng |
| `forecast` | int | Dự báo của công cụ (số lượng) |
| `naive_forecast` | int | Lượng bán tháng trước |

**`actuals`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `sku` | str | Sản phẩm |
| `month` | datetime64 | Tháng; **không có dòng khi không bán được** |
| `units` | int | Số lượng bán |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(forecasts, actuals):
    ...
```

## Yêu cầu

- Tháng không có dòng trong `actuals` là tháng bán được **0** và phải được giữ lại trong phép tính.
- `wape_pct` = tổng |forecast − thực tế| / tổng thực tế × 100, 2 chữ số.
- `bias_pct` = tổng (forecast − thực tế) / tổng thực tế × 100, 2 chữ số. Số dương nghĩa là dự báo cao hơn thực tế.
- `naive_wape_pct` = WAPE của `naive_forecast`; `beats_naive` = `yes` khi sai số tuyệt đối của công cụ thấp hơn hẳn, ngược lại `no`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `sku` | Sản phẩm |
| 2 | `wape_pct` | WAPE của công cụ (%) |
| 3 | `bias_pct` | Bias (%) |
| 4 | `naive_wape_pct` | WAPE của naive forecast (%) |
| 5 | `beats_naive` | yes / no |

**Sắp xếp:** `sku` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| sku | wape_pct | bias_pct | naive_wape_pct | beats_naive |
|---|---|---|---|---|
| Gift box | 123.08 | 84.62 | 146.15 | yes |
| Noodles | 17.86 | -8.23 | 5.9 | no |
| Oil | 16.5 | -0.98 | 12.9 | no |
| Rice | 16.68 | -6.14 | 31.98 | yes |
| Sauce | 9.26 | -1.29 | 13.5 | yes |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
