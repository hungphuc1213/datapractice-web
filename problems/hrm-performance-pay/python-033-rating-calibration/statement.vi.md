# Chuẩn bị buổi họp calibration

> Chủ đề: **Hiệu suất và lương thưởng** · Độ khó: **trung bình** · Ngôn ngữ: **Python (pandas)**

## Bối cảnh

Bạn là People Analyst tại **Orion Tech**, một công ty phần mềm (hư cấu). Quản lý A chấm rộng tay, quản lý B nghiêm khắc. Tiền thưởng không được phụ thuộc vào điều đó. Hãy liệt kê nhân viên nổi bật **trong chính team của mình**.

## Dữ liệu

**`ratings`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `employee_id` | int | Mã nhân viên |
| `manager` | str | Quản lý chấm điểm |
| `rating` | float | 1.0 đến 5.0 |

## Hàm cần viết

Viết hàm nhận các bảng dưới dạng DataFrame (tên tham số = tên bảng) và **trả về một DataFrame**:

```python
def solve(ratings):
    ...
```

## Yêu cầu

- `z_score` = (điểm − trung bình của quản lý) / độ lệch chuẩn của quản lý (mẫu, `ddof=1`), 2 chữ số. Bằng 0 khi quản lý cho mọi người cùng điểm.
- Giữ nhân viên có z-score chưa làm tròn từ 1 trở lên hoặc từ −1 trở xuống.
- `discuss` = `above team` hoặc `below team`.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `employee_id` | Mã nhân viên |
| 2 | `manager` | Quản lý |
| 3 | `rating` | Điểm |
| 4 | `manager_avg` | Trung bình của quản lý |
| 5 | `z_score` | Độ lệch so với team |
| 6 | `discuss` | above team hoặc below team |

**Sắp xếp:** `z_score` giảm dần, rồi `employee_id`. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| employee_id | manager | rating | manager_avg | z_score | discuss |
|---|---|---|---|---|---|
| 19 | Manager C | 4.6 | 3.75 | 1.94 | above team |
| 9 | Manager B | 3.8 | 3.06 | 1.49 | above team |
| 2 | Manager A | 5 | 4.68 | 1.14 | above team |
| 3 | Manager A | 5 | 4.68 | 1.14 | above team |
| 11 | Manager B | 2.5 | 3.06 | -1.14 | below team |
| 13 | Manager B | 2.5 | 3.06 | -1.14 | below team |
| 5 | Manager A | 4.3 | 4.68 | -1.38 | below team |

## Ghi chú

- Các bảng được nạp như `pd.read_csv`: cột `int` có giá trị thiếu sẽ thành `float64` với `NaN`; cột ngày là `datetime64`.
- Index của DataFrame bị bỏ qua: hãy để khóa nhóm thành **cột** (`reset_index()` hoặc `as_index=False`).
- Hàm của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
