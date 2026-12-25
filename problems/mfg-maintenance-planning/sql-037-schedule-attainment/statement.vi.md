# Kế hoạch sản xuất có thật sự được thực hiện?

> Khóa: **Manufacturing & Quality Analytics** · Chủ đề: **Bảo trì và kế hoạch sản xuất** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Nhà máy báo đạt 100% số lượng kế hoạch, mà khách vẫn chờ dòng xe của mình. Hãy đo kế hoạch theo từng dòng xe.

## Dữ liệu

**`plan`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `week_no` | INTEGER | tuần |
| `model` | TEXT | dòng xe |
| `quantity` | INTEGER | số lượng kế hoạch |

**`produced`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `batch_id` | INTEGER | lô |
| `week_no` | INTEGER | tuần |
| `model` | TEXT | dòng xe; đôi khi là dòng không có trong kế hoạch |
| `quantity` | INTEGER | số lượng làm ra |

## Yêu cầu

- Cộng các lô theo tuần và dòng xe trước.
- `produced_of_plan` = số lượng đã làm của các dòng **có trong kế hoạch**. Bỏ qua dòng ngoài kế hoạch.
- `attainment_pct` = Σ số nhỏ hơn giữa thực tế và kế hoạch theo từng dòng / Σ kế hoạch × 100, 1 chữ số.
- `models_short` = số dòng có trong kế hoạch mà làm thiếu (kể cả dòng không làm chiếc nào).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `week_no` | tuần |
| 2 | `planned` | số lượng kế hoạch |
| 3 | `produced_of_plan` | số lượng đã làm của dòng trong kế hoạch |
| 4 | `attainment_pct` | schedule attainment |
| 5 | `models_short` | số dòng làm thiếu |

**Sắp xếp:** Theo `week_no`.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| week_no | planned | produced_of_plan | attainment_pct | models_short |
|---|---|---|---|---|
| 1 | 540 | 474 | 74.8 | 2 |
| 2 | 360 | 294 | 81.7 | 1 |
| 3 | 490 | 200 | 40.8 | 3 |
| 4 | 470 | 352 | 68.1 | 1 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
