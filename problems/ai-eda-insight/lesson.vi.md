# EDA và insight cùng AI

Sau khi đổi trang checkout, trợ lý AI viết: "Conversion tăng trên cả desktop lẫn mobile, dự án thành công." Cùng tuần đó, tổng số đơn trên mỗi 100 session lại giảm. Cả hai câu đều đúng, và người chỉ đọc phần tóm tắt rất dễ ra quyết định sai.

Bài này hướng dẫn bạn dùng AI để tìm ý tưởng khi khám phá dữ liệu, giải thích những con số trông như mâu thuẫn, tìm xem biến động đến từ đâu, và viết kết luận vừa đủ với những gì dữ liệu cho phép.

## Nhờ AI đưa ra giả thuyết kiểm tra được

AI rất giỏi gợi ra những hướng bạn chưa nghĩ tới, nhưng nó không biết hướng nào đúng. Nếu hỏi chung chung, bạn sẽ nhận về một danh sách nguyên nhân nghe đều hợp lý:

```prompt-bad
Vì sao conversion của chúng ta giảm?
```

Hãy cho AI biết bạn có dữ liệu gì, và yêu cầu mỗi giả thuyết phải kèm cách bác bỏ nó:

```prompt-good
Bối cảnh: conversion (đơn hàng / session) giảm từ 4,9% xuống 3,4% sau khi trang checkout mới lên sóng ngày 1/6.
Các bảng hiện có: sessions(device, source, landing_page, started_at), orders(session_id, amount, payment_method, status).
Việc cần làm: liệt kê 6 giả thuyết. Với mỗi giả thuyết, ghi: dữ liệu cần xem, kết quả nào sẽ bác bỏ nó, và công sức (thấp, vừa, cao).
Bắt đầu từ cái dễ kiểm tra nhất. Không khẳng định giả thuyết nào đúng.
```

| Giả thuyết | Xem dữ liệu nào | Bị bác bỏ nếu |
|---|---|---|
| Khách đổi sang thiết bị khác | Tỷ trọng session theo thiết bị | Tỷ trọng không thay đổi |
| Một phương thức thanh toán bị lỗi | Tỷ lệ thanh toán thành công theo phương thức | Mọi phương thức đều ổn định |
| Một chiến dịch kéo về khách tò mò | Conversion theo nguồn | Nguồn nào cũng giảm |

Cột cuối cùng là phần đáng giá nhất. Nếu không có nó, biểu đồ nào nhìn vào cũng thấy như đang ủng hộ ý của mình. Khi đã ghi sẵn điều kiện bác bỏ, bạn biết trước kết quả nào sẽ khiến mình phải bỏ giả thuyết.

## Vì sao từng nhóm tăng mà tổng lại giảm?

| | Session trước | CR trước | Session sau | CR sau |
|---|---|---|---|---|
| Desktop | 8.000 | 6,0% | 4.000 | 6,5% |
| Mobile | 3.000 | 2,0% | 10.000 | 2,2% |
| Tổng | 11.000 | 4,9% | 14.000 | 3,4% |

![Mix effect: traffic dịch sang mobile](/lessons/ai-eda-insight/mix-effect.vi.svg)

Desktop tốt lên, mobile cũng tốt lên, vậy mà tổng giảm từ 4,9% xuống 3,4%. Nguyên nhân là lượng truy cập dồn sang mobile, nơi conversion vốn thấp. Ảnh hưởng do thay đổi cơ cấu như vậy gọi là **mix effect**. Khi hướng của tổng ngược hẳn với hướng của mọi nhóm, người ta gọi đó là nghịch lý Simpson.

Để biết phần nào do cơ cấu, phần nào do hiệu quả, bạn giữ nguyên conversion cũ và áp vào lượng truy cập mới: (4.000 × 6,0% + 10.000 × 2,0%) / 14.000 = 3,14%. Từ 4,91% xuống 3,14% là mất 1,77 điểm do cơ cấu thay đổi. Từ 3,14% lên 3,43% là thêm 0,29 điểm nhờ conversion tốt hơn. Vậy trang mới có giúp ích một chút, chỉ là sự dịch chuyển sang mobile đã che nó đi.

Ví dụ này cũng cho thấy tỷ lệ tổng luôn phải tính lại từ số đơn và số session, đừng lấy trung bình các tỷ lệ:

```sql
SUM(orders) * 100.0 / SUM(sessions)   -- đúng
AVG(conversion_rate)                  -- sai: bỏ qua quy mô của từng nhóm
```

## Biến động đến từ đâu?

Khi doanh thu thay đổi, câu hỏi tiếp theo thường là nhóm nào tạo ra thay đổi đó. Bạn tính mức đóng góp của từng nhóm so với tổng kỳ trước:

```formula
Đóng góp của một nhóm = (giá trị kỳ này − giá trị kỳ trước) ÷ tổng kỳ trước
```

![Đóng góp của từng ngành hàng](/lessons/ai-eda-insight/contribution.vi.svg)

Ví dụ doanh thu tháng 6 tăng 10% so với tháng 5:

| Ngành hàng | Tháng 5 | Tháng 6 | Thay đổi | Đóng góp |
|---|---|---|---|---|
| Skincare | 500 | 620 | +120 | +12,0% |
| Make-up | 300 | 240 | −60 | −6,0% |
| Perfume | 200 | 200 | 0 | 0,0% |
| Gift sets (mới) | 0 | 40 | +40 | +4,0% |
| Tổng | 1.000 | 1.100 | +100 | +10,0% |

Nếu chỉ báo "tăng 10%", bạn đã bỏ qua việc make-up giảm tới 20%. Các mức đóng góp cộng lại đúng bằng tăng trưởng chung, và đây cũng là cách để kiểm tra mình không bỏ sót nhóm nào.

Trường hợp cộng lại không khớp, hãy xem lại phép join giữa hai tháng. `INNER JOIN` sẽ làm rơi cả ngành hàng mới lẫn ngành hàng đã ngừng bán, nên ở đây cần dùng `FULL JOIN`.

Cũng nên nhớ rằng phép tính này chỉ cho biết biến động nằm ở đâu. Muốn biết vì sao make-up giảm, do hết hàng, do đối thủ hay do giá, bạn cần một phân tích khác.

## Viết vừa đủ với dữ liệu

AI hay viết mạnh tay hơn những gì con số cho phép. Bảng dưới là vài câu thường gặp và cách sửa:

| AI viết | Vấn đề | Nên viết |
|---|---|---|
| "Chiến dịch tạo ra mức tăng 12%" | Chưa chứng minh nguyên nhân | "Doanh thu cao hơn 12% trong thời gian chiến dịch" |
| "Khách hàng rất hài lòng" | Không có số | "82% đánh giá 4 sao trở lên (n = 640)" |
| "Miền Nam bùng nổ 300%" | Mẫu quá nhỏ | "Từ 2 lên 8 đơn, chưa đủ để kết luận" |
| "Doanh số luôn tăng vào tháng 6" | Chỉ có dữ liệu một năm | "Doanh số tăng trong tháng 6/2026. Chưa có năm khác để so" |

Một insight trọn vẹn nêu được phát hiện, bằng chứng, ý nghĩa và bước tiếp theo. So hai câu sau sẽ thấy khác biệt. Câu "Mobile chiếm 71% session" mới dừng ở quan sát. Còn đây là một insight:

> Mobile tăng từ 27% lên 71% session nhưng conversion chỉ bằng một phần ba desktop. Nếu conversion trên mobile tăng từ 2,2% lên 3%, ta có thêm khoảng 80 đơn cho mỗi 10.000 session. Đề xuất thử nghiệm checkout một trang trên mobile trong tháng 7.

## Nhờ AI phản biện

Trợ lý AI có xu hướng đồng ý với người hỏi. Vì vậy trước khi trình bày, bạn nên yêu cầu nó đóng vai người khó tính:

```prompt-good
Hãy đóng vai một CFO đa nghi. Kết luận của tôi: "Trang checkout mới hiệu quả, conversion tăng trên từng thiết bị."
Đưa ra 3 lý do mạnh nhất khiến kết luận này có thể sai. Với mỗi lý do: con số chính xác bạn sẽ đòi tôi đưa ra.
Không bịa dữ liệu, và không cần lịch sự.
```

Nếu có câu hỏi nào bạn chưa trả lời được, đó chính là query tiếp theo cần viết.

## Khám phá một bảng mới

Khi mở một bảng lần đầu, bạn có thể đi theo trình tự này:

1. Xem kích thước và grain: số dòng, khóa duy nhất, khoảng thời gian.
2. Tìm chỗ trống: tỷ lệ NULL từng cột, những ngày bị thiếu.
3. Xem phân phối: nhỏ nhất, trung vị, lớn nhất, 10 giá trị phổ biến nhất.
4. Xem quan hệ: chỉ số theo nhóm và theo tuần.
5. Ghi ra ba điều khiến bạn bất ngờ, rồi đi kiểm tra.

AI viết ba bước đầu rất nhanh. Bạn chỉ cần nhắc nó đừng vội diễn giải:

```prompt
Viết SQL cho bước 1 đến bước 3 trên bảng bên dưới, dùng PostgreSQL, mỗi bước một query.
Không diễn giải gì cả: tôi sẽ chạy query rồi gửi kết quả cho bạn.
[định nghĩa bảng]
```

> [!TRY]
>
> Trợ lý viết: "Giá trị đơn trung bình tăng từ 200 lên 210 nghìn, vậy voucher có hiệu quả." Trong thời gian chạy voucher, số đơn giảm từ 1.000 xuống 700. Bạn sẽ kiểm tra điều gì đầu tiên?

> [!ANSWER]
>
> Tính lại doanh thu trước. Doanh thu đi từ 200 triệu xuống 147 triệu, tức là giảm 26,5%.
>
> Giá trị đơn trung bình có thể tăng chỉ vì các đơn nhỏ biến mất, ví dụ khi voucher yêu cầu giá trị tối thiểu. Tiếp theo bạn xem phân phối giá trị đơn trước và sau, số khách hàng, và kiểm tra hai giai đoạn so sánh có cùng các thứ trong tuần hay không.

## Tóm lại

AI giúp bạn có nhiều ý tưởng, còn dữ liệu giúp bạn loại bớt. Tỷ lệ tổng phải tính từ thành phần, và các mức đóng góp phải cộng lại bằng tổng biến động. Khi hai việc xảy ra cùng lúc, bạn mới chỉ biết chúng xảy ra cùng lúc, chưa thể kết luận việc này gây ra việc kia.
