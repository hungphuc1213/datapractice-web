# Power Query nâng cao

Phòng tài chính gửi UrbanCart file chỉ tiêu năm 2026: ba dòng cho ba vùng, mười hai cột cho mười hai tháng. Nhìn trên Excel thì gọn, nhưng Power BI không vẽ nổi một biểu đồ theo tháng từ file này, vì "tháng" đang nằm ở tên cột chứ không nằm trong dữ liệu.

Ở khóa Fundamentals bạn đã làm sạch từng ô. Bài này nói về **hình dạng** của bảng: khi nào cần xoay cột thành dòng, khi nào làm ngược lại, và làm sao ghép hai bảng mà tổng tiền không bị phồng lên.

## 1. Unpivot: đưa tháng từ tên cột vào dữ liệu

Bảng dùng cho phân tích nên có mỗi dòng một sự việc, mỗi cột một thuộc tính. **Unpivot** giữ nguyên cột `region`, còn mỗi ô tháng được tách ra thành một dòng riêng.

![Unpivot chuyển các cột tháng thành dòng](/lessons/pbii-power-query/unpivot.vi.svg)

Ba dòng với mười hai cột tháng trở thành 36 dòng. Tổng chỉ tiêu trước và sau phải bằng nhau: 1.544.000.000 đồng. Đây là phép kiểm tra nhanh nhất cho mọi lần unpivot.

Power Query có hai lệnh gần giống nhau:

| Lệnh | Bạn chọn cột nào | Khi file có thêm cột tháng mới |
|---|---|---|
| Unpivot Only Selected Columns | Các cột tháng | Tháng mới bị bỏ sót, vẫn nằm ở dạng cột |
| Unpivot Other Columns | Các cột **giữ lại**, ví dụ `region` | Tháng mới tự được xoay theo |

Với file được gửi đều đặn, hãy chọn *Unpivot Other Columns*. Các cột cần giữ thường cố định, còn các cột tháng sẽ thay đổi. Trong bài tập trên web, bước *Unpivot Columns* chỉ xoay đúng những cột bạn chọn.

Ô trống không tạo ra dòng nào sau khi unpivot. Nếu ô trống có nghĩa là 0, bạn cần thay nó bằng 0 trước.

## 2. File làm ra để in

Đội kho gửi báo cáo tồn kho đã trình bày sẵn cho đẹp:

| warehouse | category | jan |
|---|---|---|
| Binh Duong | Electronics | 298 |
| | Home & Kitchen | 488 |
| | … | … |
| | Total | 2.161 |

File này có ba chỗ cần xử lý, và thứ tự các bước là quan trọng:

1. **Fill Down** cột `warehouse`, để mỗi dòng biết mình thuộc kho nào.
2. **Lọc bỏ dòng `Total`**. Nếu quên, tổng tháng 1 thành 13.252 thay vì 6.626, đúng gấp đôi.
3. **Unpivot** các cột tháng.

Fill Down phải chạy khi dữ liệu còn nguyên thứ tự. Bạn mà sắp xếp hoặc lọc trước, ô trống có thể nhận nhầm tên của kho khác.

> [!WARNING] Gấp đôi mà không báo lỗi
>
> Dòng tổng nằm lẫn trong dữ liệu không làm Power Query báo lỗi. Con số chỉ cao gấp đôi. Mỗi khi nhận file từ Excel, hãy xem các giá trị khác nhau của cột phân loại và tìm chữ `Total`, `Tổng` hoặc ô trống.

## 3. Group By trước khi merge

`refunds` có 240 lần hoàn tiền cho 163 đơn, vì ngân hàng tách một số khoản thành hai lần chi. Kiểm toán muốn biết tỷ lệ hoàn trên giá trị đã bán. Nếu merge thẳng `refunds` với `fact_orders`, những đơn hoàn hai lần sẽ mang giá trị bán vào hai lần.

![Group By trước khi merge](/lessons/pbii-power-query/group-first.vi.svg)

Trên toàn bộ dữ liệu, sai lệch này không nhỏ:

| Cách làm | Giá trị đã bán | Đã hoàn | Tỷ lệ |
|---|---|---|---|
| Merge ngay | 217.079.850 | 114.634.000 | 52,8% |
| Group By `order_id` rồi merge | 141.926.250 | 114.634.000 | 80,8% |

Số tiền hoàn đúng ở cả hai dòng, chỉ có mẫu số bị phồng. Vì vậy, trước khi merge bạn hãy tự hỏi: **mỗi dòng của từng bảng đại diện cho cái gì?** Ở đây một bên là lần chi tiền, một bên là đơn hàng. Đưa hai bảng về cùng một mức chi tiết rồi mới ghép.

*Group By* trong chế độ *Advanced* cho phép tính nhiều cột cùng lúc. Hồ sơ khách hàng là một ví dụ: gom theo `customer_id`, rồi lấy số đơn (Count Rows), ngày mua đầu tiên (Min của `order_date`), ngày gần nhất (Max) và tổng chi (Sum).

## 4. Pivot: chiều ngược lại

Đôi khi người nhận cần một bảng ngang để dán vào email, chẳng hạn mỗi kênh một dòng, mỗi trạng thái đơn một cột. **Pivot Column** lấy các giá trị của một cột làm tên cột mới:

| channel | Completed | Cancelled | Returned |
|---|---|---|---|
| App | 248 | 21 | 13 |
| Social | 49 | 5 | 3 |

Phải làm sạch text trước khi pivot. Trong file xuất, `status` có 11 cách viết cho ba trạng thái, ví dụ `COMPLETED` và `Completed ` (thừa dấu cách ở cuối). Pivot ngay sẽ cho ra 11 cột.

Pivot hợp với bảng để đọc. Trong model của Power BI, bạn giữ bảng ở dạng dài và để visual tự xoay.

## 5. Tìm những gì đang thiếu

Merge không chỉ dùng để thêm cột. Kiểu **Left Anti** trả về những dòng của bảng thứ nhất *không* có dòng tương ứng ở bảng thứ hai.

![Hộp thoại Merge với sáu kiểu join](/pbi/pq-join-kinds.webp)

Lấy `dim_customer` nối Left Anti với đơn của năm 2026, bạn có danh sách khách chưa mua lần nào trong năm nay. Sau bước này không cần expand cột nào, vì bảng thứ hai không có gì để lấy.

| Câu hỏi | Kiểu join |
|---|---|
| Thêm thông tin sản phẩm vào đơn | Left Outer |
| Khách nào chưa mua trong năm nay | Left Anti |
| Chỉ những khách có mua | Inner |

> [!TRY]
>
> Nhân viên gửi file khảo sát: cột `customer_id`, rồi các cột `q1`, `q2`, `q3` chứa điểm từ 1 đến 5. Có 200 khách, 30 khách bỏ trống `q3`. Bạn chọn `customer_id` và bấm *Unpivot Other Columns*. Kết quả có bao nhiêu dòng?

> [!ANSWER]
>
> 570 dòng. 200 khách × 3 câu hỏi là 600, trừ đi 30 ô trống không tạo ra dòng nào.
>
> Khi tính điểm trung bình của `q3`, bạn chia cho 170 người đã trả lời, và đó là điều bạn muốn. Nếu thay ô trống bằng 0 trước khi unpivot, điểm trung bình sẽ bị kéo xuống một cách sai lệch.

## Tóm lại

Nếu tháng, năm hoặc khu vực nằm ở tên cột thì hãy unpivot. Bỏ dòng tổng trước khi nạp. Đưa hai bảng về cùng mức chi tiết trước khi merge. Sau mỗi bước đổi hình dạng, hãy so lại tổng tiền và số dòng với bảng gốc.
