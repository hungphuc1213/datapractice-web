# Ứng viên phải chờ ở đâu?

> Chủ đề: **Phân tích tuyển dụng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Ứng viên giỏi nhận offer nơi khác trong lúc chờ. Hãy tìm bước mất nhiều thời gian nhất trong quy trình tuyển dụng.

## Dữ liệu

**`stage_log`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `application_id` | int | Hồ sơ |
| `stage` | str | Applied, Screened, Interviewed, Offered hoặc Accepted |
| `reached_on` | datetime64 | Ngày đạt tới giai đoạn (dòng chưa sắp xếp) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(stage_log):
    ...
```

## Yêu cầu

- Bốn dòng, theo thứ tự quy trình: `Applied → Screened`, `Screened → Interviewed`, `Interviewed → Offered`, `Offered → Accepted`.
- `candidates` = số hồ sơ đạt tới giai đoạn **thứ hai**. `pass_rate_pct` = candidates / số hồ sơ đạt giai đoạn **đầu** của bước × 100, 1 chữ số.
- `median_days` = trung vị thời gian giữa hai giai đoạn. `over_14_days` = số ứng viên chờ hơn 14 ngày.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `step` | Bước |
| 2 | `candidates` | Số ứng viên qua bước |
| 3 | `pass_rate_pct` | Tỷ lệ qua bước |
| 4 | `median_days` | Trung vị số ngày |
| 5 | `over_14_days` | Chờ hơn 14 ngày |

**Sắp xếp:** thứ tự quy trình. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (4/4 dòng)

| step | candidates | pass_rate_pct | median_days | over_14_days |
|---|---|---|---|---|
| Applied → Screened | 24 | 88.9 | 3.5 | 2 |
| Screened → Interviewed | 17 | 70.8 | 13 | 5 |
| Interviewed → Offered | 12 | 70.6 | 5.5 | 0 |
| Offered → Accepted | 9 | 75 | 3 | 2 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
