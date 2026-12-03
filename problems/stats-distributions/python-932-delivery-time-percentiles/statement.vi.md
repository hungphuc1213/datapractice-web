# P50, P90 và P99 thời gian giao theo thành phố

> Chủ đề: **Phân phối** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Thời gian giao của **GoFood** (hư cấu) bị lệch phải: phần lớn đơn giao nhanh, một số ít rất lâu. Cam kết chất lượng dịch vụ (SLA) được viết bằng percentile chứ không bằng mean.

## Dữ liệu

**`deliveries`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | int | Mã đơn |
| `city` | str | Thành phố |
| `minutes` | float | Thời gian giao (phút) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(deliveries):
    ...
```

## Yêu cầu

- Mỗi `city` một dòng, kèm số đơn `orders`.
- `p50`, `p90`, `p99` = percentile thứ 50, 90 và 99 của `minutes` trong thành phố, dùng `quantile` của pandas với nội suy tuyến tính mặc định.
- Làm tròn ba percentile **1 chữ số thập phân**; sắp `city` A → Z.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | Thành phố |
| 2 | `orders` | Số đơn |
| 3 | `p50` | Trung vị số phút giao, 1 chữ số |
| 4 | `p90` | Percentile 90, 1 chữ số |
| 5 | `p99` | Percentile 99, 1 chữ số |

**Sắp xếp:** `city` A → Z. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| city | orders | p50 | p90 | p99 |
|---|---|---|---|---|
| Da Nang | 22 | 27.8 | 47.6 | 61.2 |
| HCMC | 19 | 29 | 38.5 | 41.7 |
| Hanoi | 20 | 27.8 | 44.9 | 53.9 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
