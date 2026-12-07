# Hệ thống dữ liệu

Trước khi đến câu query SQL hay dashboard của bạn, dữ liệu đi qua nhiều hệ thống. Là analyst, bạn không cần tự xây chúng, nhưng cần biết số liệu của mình đến từ đâu và vì sao đôi khi nó bị trễ hoặc lệch.

## 1. Dữ liệu được lưu ở đâu

| Hệ thống | Dùng để | Dạng dữ liệu | Ví dụ |
|---|---|---|---|
| **Database (vận hành)** | Chạy app: lưu từng đơn hàng, thanh toán, lần đăng nhập ngay khi xảy ra | Có cấu trúc, trạng thái hiện tại | Database PostgreSQL hoặc MySQL của app |
| **Data warehouse** | Phân tích và báo cáo cho toàn công ty | Có cấu trúc, đã làm sạch, giữ lịch sử | BigQuery, Snowflake, Redshift, một PostgreSQL dành cho báo cáo |
| **Data lake** | Lưu khối lượng lớn dữ liệu thô với chi phí rẻ, mọi định dạng | File có cấu trúc, bán cấu trúc và phi cấu trúc | File trên cloud storage (S3, GCS) |

Nhiều công ty hiện kết hợp hai loại sau ("lakehouse"), nhưng ý tưởng vẫn vậy: dữ liệu thô được lưu rẻ, và một lớp đã làm sạch, đã mô hình hóa được dùng để phân tích.

## 2. OLTP và OLAP

| | **OLTP** (Online Transaction Processing) | **OLAP** (Online Analytical Processing) |
|---|---|---|
| Mục đích | Ghi nhận giao dịch | Phân tích nhiều giao dịch |
| Câu query điển hình | "Thêm đơn hàng này", "cập nhật số dư này" | "Doanh thu theo tháng và khu vực trong 3 năm" |
| Số dòng mỗi query | Vài dòng | Hàng triệu dòng |
| Nằm ở | Database vận hành | Data warehouse |
| Người dùng chính | Ứng dụng | Analyst, BI tool |

![OLTP và OLAP](/lessons/fnd-data-systems/oltp-vs-olap.svg)

Chạy query phân tích nặng trực tiếp trên database OLTP có thể làm app chậm với khách hàng thật. Đó là một lý do cần warehouse riêng.

## 3. ETL, ELT và pipeline

**Pipeline** chuyển dữ liệu từ các nguồn (database của app, cổng thanh toán, công cụ marketing, bảng tính) vào warehouse theo lịch.

- **ETL** (Extract → Transform → Load): dữ liệu được làm sạch và định hình lại *trước khi* nạp vào warehouse. Phổ biến khi lưu trữ và tính toán còn đắt.
- **ELT** (Extract → Load → Transform): nạp dữ liệu thô trước, rồi biến đổi *ngay trong* warehouse bằng SQL. Phổ biến với các cloud warehouse hiện đại; công cụ như dbt làm theo cách này.

Pipeline thường chạy theo giờ hoặc theo ngày. Điều đó giải thích những câu hỏi hay gặp:

- "Sao dashboard chưa có đơn hôm nay?" Job hằng ngày chưa chạy.
- "Sao số của tài chính khác số của em?" Khác nguồn, khác thời điểm cập nhật, hoặc khác quy tắc biến đổi.

## 4. BI tool

**BI (Business Intelligence) tool** kết nối với warehouse và biến bảng thành biểu đồ, dashboard mà người dùng kinh doanh tự lọc được. Lựa chọn phổ biến: **Looker Studio** (miễn phí, hệ sinh thái Google), **Power BI** (hệ sinh thái Microsoft) và **Tableau**.

## 5. Bức tranh toàn cảnh

![Từ hệ thống nguồn đến quyết định](/lessons/fnd-data-systems/data-stack.svg)

```
Database app ─┐
API thanh toán ┼─► Pipeline (ETL / ELT) ─► Data warehouse ─► SQL / Python ─► Dashboard BI
Marketing    ─┘        (theo lịch)          (+ data lake)      (analyst)       (người dùng kinh doanh)
```

## Ghi nhớ

- Database vận hành chạy app; warehouse phục vụ phân tích; lake lưu dữ liệu thô với chi phí rẻ.
- OLTP = nhiều thao tác ghi nhỏ; OLAP = query phân tích lớn, chủ yếu đọc.
- ETL biến đổi trước khi nạp; ELT nạp trước, biến đổi trong warehouse.
- Pipeline chạy theo lịch, nên số liệu có thể trễ hoặc lệch giữa các nguồn.
