# Biến file chỉ tiêu thành bảng dữ liệu

> Khóa: **Intermediate Power BI** · Chủ đề: **Power Query nâng cao** · Độ khó: **dễ** · Dạng bài: **Power Query**

## Bối cảnh

Phòng tài chính lưu chỉ tiêu doanh thu 2026 trong một file kế hoạch, mỗi tháng một cột. File này dễ đọc bằng mắt, nhưng model không thể nối mười hai cột với bảng Date. Model cần mỗi vùng, mỗi tháng là một dòng.

File gốc (vài cột đầu):

| region | jan | feb | … |
|---|---|---|---|
| Central | 34.000.000 | 22.000.000 | … |

Bảng cần có:

| region | month | target_amount |
|---|---|---|
| Central | jan | 34.000.000 |
| Central | feb | 22.000.000 |

## Yêu cầu

- Bắt đầu từ `targets_2026`.
- Giữ `region`, chuyển mọi cột tháng thành dòng (**Unpivot Other Columns**).
- Đổi tên `Attribute` → `month` và `Value` → `target_amount`.
- Giữ `region`, `month`, `target_amount`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `region`, `month`, `target_amount`, đúng thứ tự này (thứ tự dòng không quan trọng). Bảng nguồn: `targets_2026` (xem tab *Data*).

