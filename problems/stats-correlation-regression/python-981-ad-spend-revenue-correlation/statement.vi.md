# Tương quan Pearson giữa chi phí quảng cáo và doanh thu theo kênh

> Chủ đề: **Tương quan & hồi quy tuyến tính** · Độ khó: **dễ** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

**TrailNest** (hư cấu) muốn biết ở kênh nào doanh thu biến động cùng chi phí quảng cáo. Hãy tính tương quan Pearson của từng kênh và tỷ lệ biến động doanh thu nó giải thích được (r²).

## Dữ liệu

**`weekly_marketing`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `week` | datetime64 | Ngày đầu tuần |
| `channel` | str | Kênh quảng cáo |
| `ad_spend` | float | Chi phí quảng cáo trong tuần (triệu đồng) |
| `revenue` | float | Doanh thu ghi nhận trong tuần (triệu đồng) |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(weekly_marketing):
    ...
```

## Yêu cầu

- Mỗi `channel` một dòng, kèm số tuần `weeks`.
- `pearson_r` = tương quan Pearson giữa `ad_spend` và `revenue` trong kênh; `r_squared` = r².
- Làm tròn cả hai **4 chữ số thập phân** (r² tính từ r chưa làm tròn); sắp `pearson_r` từ cao xuống thấp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `channel` | Kênh |
| 2 | `weeks` | Số tuần |
| 3 | `pearson_r` | Hệ số Pearson r, 4 chữ số |
| 4 | `r_squared` | r², 4 chữ số |

**Sắp xếp:** `pearson_r` giảm dần. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| channel | weeks | pearson_r | r_squared |
|---|---|---|---|
| Google | 10 | 0.9727 | 0.9462 |
| Facebook | 10 | 0.5402 | 0.2918 |
| TikTok | 10 | 0.0253 | 0.0006 |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
