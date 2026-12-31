# Làm sạch báo cáo tồn kho dạng in

> Khóa: **Intermediate Power BI** · Chủ đề: **Power Query nâng cao** · Độ khó: **trung bình** · Dạng bài: **Power Query**

## Bối cảnh

Đội kho gửi một báo cáo làm ra để in: tên kho chỉ ghi một lần ở đầu mỗi khối, cuối mỗi khối có dòng `Total`, và mỗi tháng là một cột. Nếu nạp nguyên như vậy, các dòng tổng sẽ bị cộng hai lần.

Một khối của báo cáo:

| warehouse | category | jan | … |
|---|---|---|---|
| Binh Duong | Electronics | 298 | … |
|  | Home & Kitchen | 488 | … |
|  | Total | 2.161 | … |

## Yêu cầu

- Bắt đầu từ `stock_report`.
- Điền các ô `warehouse` trống bằng tên kho phía trên (**Fill Down**).
- Bỏ các dòng có `category` là `Total`.
- Chuyển các cột tháng thành dòng, rồi đổi tên `Attribute` → `month` và `Value` → `stock_units`.
- Giữ `warehouse`, `category`, `month`, `stock_units`.

## Kết quả

Bảng do bước cuối cùng trả về, gồm các cột `warehouse`, `category`, `month`, `stock_units`, đúng thứ tự này (thứ tự dòng không quan trọng). Bảng nguồn: `stock_report` (xem tab *Data*).

