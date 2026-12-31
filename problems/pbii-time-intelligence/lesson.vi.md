# Time intelligence nâng cao

Tháng 7/2026, giám đốc UrbanCart mở báo cáo và thấy doanh thu năm nay giảm 59,5% so với năm ngoái. Cuộc họp khẩn được gọi ngay trong buổi sáng. Đến trưa mới có người để ý: năm 2026 mới đi được sáu tháng, còn cột năm 2025 có đủ mười hai tháng.

Các hàm thời gian không sai, chúng chỉ so đúng những gì bạn yêu cầu. Bài này nói về những lần câu hỏi về thời gian phức tạp hơn "tháng này so với tháng trước".

## 1. Năm không phải lúc nào cũng bắt đầu từ tháng 1

Nhiều công ty khóa sổ vào 31/3, 30/6 hoặc 30/9. `DATESYTD` có đối số thứ hai cho trường hợp này: **ngày cuối** của năm tài chính, viết theo thứ tự tháng-ngày.

```dax
Revenue FYTD =
CALCULATE ( [Revenue], DATESYTD ( dim_date[date], "06-30" ) )
```

| Tháng | Revenue | Lũy kế năm dương lịch | Lũy kế năm tài chính |
|---|---|---|---|
| 5/2025 | 143.210.450 | 575.857.900 | 1.340.931.100 |
| 6/2025 | 119.375.050 | 695.232.950 | 1.460.306.150 |
| 7/2025 | 98.527.450 | 793.760.400 | 98.527.450 |

Đến tháng 7, cột cuối quay về từ đầu. Trên bảng Date, hãy thêm luôn cột năm tài chính, để người xem lọc và nhóm theo đúng năm của công ty.

## 2. Cửa sổ trượt: ba tháng, mười hai tháng

Tháng 11/2025 bán được 210,3 triệu, gần gấp đôi tháng 10. Nhìn từng tháng thì khó biết xu hướng. Trung bình ba tháng lấy tháng hiện tại và hai tháng liền trước, rồi trượt theo từng dòng.

![Cửa sổ ba tháng trượt qua cuối năm](/lessons/pbii-time-intelligence/window.vi.svg)

`DATESBETWEEN` tạo ra khoảng ngày đó từ ngày đầu đến ngày cuối. `EDATE` với số âm lùi về trước: từ 1/2/2026 lùi hai tháng là 1/12/2025.

```dax
Revenue 3M =
CALCULATE (
    [Revenue],
    DATESBETWEEN (
        dim_date[date],
        EDATE ( MIN ( dim_date[date] ), -2 ),
        MAX ( dim_date[date] )
    )
)
```

Công thức trên trả về **tổng** ba tháng. Muốn có trung bình, hãy tính từng tháng rồi lấy trung bình bằng `AVERAGEX ( VALUES ( dim_date[month_start] ), [Revenue] )` trong cùng khoảng ngày. Đừng chia cứng cho 3, vì tháng đầu tiên của dữ liệu không có hai tháng trước đó.

> [!WARNING] DATESINPERIOD và ngày cuối tháng
>
> Bạn sẽ gặp rất nhiều công thức viết `DATESINPERIOD ( dim_date[date], MAX ( dim_date[date] ), -3, MONTH )`. Hàm này lùi từ ngày **cuối**. Từ 28/2 lùi ba tháng là 28/11, nên khoảng ngày bắt đầu từ 29/11 và dính thêm hai ngày của tháng 11. Trung bình tháng 2/2026 vì thế ra 90,4 triệu thay vì 118,2 triệu, do phép tính chia cho bốn tháng. Tháng 4, 6 và 11 cũng bị lệch. Các tháng khác thì đúng, nên lỗi này rất khó nhận ra.

Cửa sổ 12 tháng còn có một ưu điểm nữa: lúc nào nó cũng chứa đủ một mùa Tết và một đợt giảm giá cuối năm, nên hai con số bất kỳ đều so được với nhau.

> [!WARNING] Những tháng chưa tới
>
> Bảng Date của UrbanCart kéo dài đến 31/12/2026, còn đơn hàng dừng ở tháng 6. Cửa sổ của tháng 7 vẫn chứa tháng 5 và tháng 6 nên vẫn ra số, và biểu đồ vẽ tiếp một đường không có thật. Hãy bọc phép tính trong `IF ( NOT ISBLANK ( [Revenue] ), … )`.

## 3. Cộng dồn qua nhiều năm

`TOTALYTD` quay về 0 mỗi khi sang năm mới. Khi cần một đường đi lên từ ngày mở bán đến nay, bạn phải tự viết điều kiện:

```dax
Revenue to Date =
VAR LastDay = MAX ( dim_date[date] )
RETURN
    CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] <= LastDay )
```

`LastDay` phải được lưu lại **trước**. Nó giữ ngày cuối của dòng hiện tại, còn `ALL` thì gỡ bộ lọc của dòng đó đi để nhìn được các năm trước.

## 4. So sánh công bằng

Quay lại cuộc họp khẩn. Để so công bằng, hãy cắt năm 2025 ở đúng ngày mà dữ liệu 2026 dừng lại, rồi mới tính tăng trưởng.

![Hai cách so năm 2026 với năm 2025](/lessons/pbii-time-intelligence/fair.vi.svg)

Doanh thu đúng là có giảm, nhưng giảm 10,9% chứ không phải 59,5%. Và khi so công bằng, ta thấy được điều đáng bàn:

| Kênh | So với cả năm 2025 | So với tháng 1–6/2025 |
|---|---|---|
| App | −51,1% | +3,2% |
| Marketplace | −55,8% | +5,2% |
| Website | −70,0% | −34,2% |
| Social | −68,6% | −36,2% |

App và Marketplace vẫn tăng. Website và Social mới là nơi cần xem lại. Ở cột giữa, cả bốn kênh đều "sụp đổ" nên không ai nhìn ra khác biệt này.

Cách viết gồm hai bước: tìm ngày có đơn cuối cùng, rồi chỉ dời những ngày không vượt quá mốc đó về năm trước.

```dax
Revenue LY to Date =
VAR LastOrder =
    CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )
RETURN
    CALCULATE (
        [Revenue],
        SAMEPERIODLASTYEAR (
            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )
        )
    )
```

Với số liệu **theo ngày**, còn một kiểu lệch nữa. Ngày 7/6/2026 là Chủ nhật, còn 7/6/2025 là thứ Bảy. Ngành bán lẻ thường lùi 364 ngày, tức đúng 52 tuần, bằng `DATEADD ( dim_date[date], -364, DAY )` để so Chủ nhật với Chủ nhật. Riêng Tết thì mỗi năm rơi vào một ngày khác, nên cần một bảng đối chiếu do bạn tự lập.

## 5. Tồn kho: con số không cộng theo thời gian

Doanh thu ba tháng cộng lại thành doanh thu quý. Tồn kho thì không, vì cùng một lô hàng được đếm lại mỗi tháng.

![Tồn kho quý 1 năm 2026](/lessons/pbii-time-intelligence/stock.vi.svg)

Loại số liệu này gọi là **semi-additive**: cộng theo ngành hàng, theo kho thì được, cộng theo thời gian thì không. Số dư tài khoản và số nhân viên cũng vậy. Với chúng, ta lấy giá trị ở cuối kỳ:

```dax
Closing Stock =
CALCULATE (
    SUM ( fact_stock[stock_units] ),
    LASTNONBLANK ( dim_date[date], CALCULATE ( SUM ( fact_stock[stock_units] ) ) )
)
```

`LASTNONBLANK` tìm ngày cuối cùng **có số đếm**. `LASTDATE` thì chỉ lấy ngày cuối trên lịch. Tháng 1/2026, kho đếm vào thứ Sáu ngày 30, nên `LASTDATE` trả về ngày 31 và ô đó để trống.

> [!TRY]
>
> Trên bảng theo tháng của năm 2026, measure `Revenue YoY %` hiện −100% ở mọi tháng từ tháng 7 đến tháng 12. Vì sao, và sửa thế nào?
>
> ```dax
> Revenue YoY % =
> VAR LastYear =
>     CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )
> RETURN
>     DIVIDE ( [Revenue] - LastYear, LastYear )
> ```

> [!ANSWER]
>
> Tháng 7/2026 chưa có đơn nào nên `[Revenue]` để trống. Trong phép trừ, ô trống được tính như 0, nên kết quả là (0 − LastYear) / LastYear = −100%.
>
> Hãy kiểm tra kỳ hiện tại trước:
>
> ```dax
> Revenue YoY % =
> VAR Now = [Revenue]
> VAR LastYear =
>     CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )
> RETURN
>     IF ( NOT ISBLANK ( Now ), DIVIDE ( Now - LastYear, LastYear ) )
> ```
>
> Cách này chữa được các dòng theo tháng. Dòng Total vẫn so nửa năm với cả năm, nên ở đó bạn cần `Revenue LY to Date` ở phần 4.

## Tóm lại

Trước khi viết công thức thời gian, hãy trả lời ba câu: năm bắt đầu từ tháng nào, dữ liệu dừng ở ngày nào, và con số này có cộng theo thời gian được không. Phần lớn báo cáo sai về thời gian là do bỏ qua một trong ba câu đó, chứ không phải do viết sai DAX.
