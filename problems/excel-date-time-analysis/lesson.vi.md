# Phân tích ngày & giờ

## 1. Ngày là số

Excel lưu một ngày dưới dạng số ngày kể từ năm 1900: 2026-07-15 là **46218**. Giờ là một phần của ngày: 12:00 = 0.5, 18:00 = 0.75. Dấu thời gian chứa cả hai: 46218.75 = 2026-07-15 18:00. Định dạng ô chỉ thay đổi cách hiển thị con số.

![Ngày tháng là số](/lessons/excel-date-time-analysis/date-serial.svg)

Vì vậy tính toán với ngày chỉ là phép tính số học:

```text
=D2-C2                 số đêm giữa ngày nhận và trả phòng
=C2-settings!$B$2      một ngày sớm hơn 2 ngày
=C2-settings!$A$2      số ngày tính từ ngày báo cáo (âm = đã qua)
```

**Đừng bao giờ dựa báo cáo vào `TODAY()`**: nó đổi mỗi ngày nên không ai kiểm tra lại được số liệu hôm qua. Hãy đặt ngày báo cáo vào một ô.

## 2. Tách và tạo ngày

| Hàm | Ví dụ (2026-07-15 18:30) |
|---|---|
| `YEAR`, `MONTH`, `DAY` | 2026, 7, 15 |
| `WEEKDAY(d, 2)` | 3 (Thứ Hai = 1 … Chủ nhật = 7) — kiểu mặc định 1 bắt đầu từ **Chủ nhật** |
| `DATE(n, t, ng)` | tạo một ngày: `DATE(YEAR(d),MONTH(d),1)` = ngày đầu tháng |
| `INT(ts)` | phần ngày của dấu thời gian (làm tròn **xuống**) |
| `HOUR`, `MINUTE` | 18, 30 |

## 3. Cuối tháng và bước nhảy tháng

![Cuối tháng và bước nhảy tháng](/lessons/excel-date-time-analysis/month-steps.svg)

```text
=EOMONTH(d, 0)        ngày cuối của tháng chứa d
=EOMONTH(d, -1)+1     ngày đầu của tháng chứa d
=EOMONTH(d, 1)        ngày cuối của tháng sau
=EDATE(d, 3)          cùng ngày sau 3 tháng (31/1 + 1 tháng = 28/2)
```

## 4. Khoảng cách giữa hai ngày

```text
=DATEDIF(bắt_đầu, kết_thúc, "Y")       số năm tròn (ngày kỷ niệm được tính)
=DATEDIF(bắt_đầu, kết_thúc, "M")       số tháng tròn
=NETWORKDAYS(bắt_đầu, kết_thúc, ngày_nghỉ)   Thứ Hai-Thứ Sáu, tính cả hai đầu, trừ ngày nghỉ
```

`YEAR(kết_thúc)-YEAR(bắt_đầu)` **không** phải là tuổi: người sinh tháng 12 chưa tới sinh nhật vào tháng 7.

## 5. Kỳ

| Kỳ | Công thức |
|---|---|
| Quý theo lịch | `ROUNDUP(MONTH(d)/3, 0)` |
| Năm tài chính bắt đầu tháng 4, đặt tên theo năm kết thúc | `YEAR(EDATE(d, 9))` |
| Quý tài chính (tháng 4 = Q1) | `ROUNDUP(MONTH(EDATE(d, -3))/3, 0)` |

## 6. Khoảng thời gian

Kỳ lưu trú, gói thuê bao và hợp đồng là các khoảng `[bắt_đầu, kết_thúc)`. Hai câu hỏi kinh điển:

```text
D có nằm trong không?   bắt_đầu <= D VÀ kết_thúc > D
                        =COUNTIFS(cột_bắt_đầu, "<="&D, cột_kết_thúc, ">"&D)
Bao nhiêu ngày nằm trong kỳ [P1, P2)?
                        =MAX(0, MIN(kết_thúc, P2) - MAX(bắt_đầu, P1))
```

Quyết định một lần xem ngày kết thúc có được tính không (ngày trả phòng: không phải một đêm) rồi áp dụng nhất quán ở mọi nơi.
