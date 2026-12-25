# Chuẩn hóa dữ liệu với Power Query

Hệ thống bán hàng của UrbanCart xuất ra bảng `orders_raw` gồm 2.461 dòng. Đếm kỹ lại chỉ có 2.431 đơn, vì tác vụ xuất dữ liệu đã chạy hai lần vào vài ngày. Nếu nạp thẳng vào model, doanh thu sẽ cao hơn thực tế mà không visual nào báo lỗi.

Trong bài này, bạn học cách phát hiện những vấn đề như vậy trước khi chỉnh sửa, chọn cách xử lý phù hợp cho từng loại lỗi, sắp xếp các bước cho đúng thứ tự, và dùng số dòng để chứng minh dữ liệu không bị thêm hay mất.

## Power Query hoạt động thế nào?

Power Query làm công việc thường gọi là **ETL**: lấy dữ liệu từ nguồn, biến đổi, rồi nạp vào model. Mỗi thao tác của bạn được ghi lại thành một *applied step*, và cả chuỗi bước chạy lại mỗi lần refresh.

![Power Query Editor: danh sách query, dữ liệu xem trước và Applied steps](/pbi/pq-editor.webp)

Dữ liệu nguồn không hề bị sửa, bạn chỉ đang mô tả cách biến đổi nó. Vì ai mở file cũng đọc được danh sách bước, bạn nên đặt tên bước có nghĩa để người sau hiểu dữ liệu đã đi qua những gì.

Với nguồn như SQL Server, Power Query còn có thể đẩy các bước lọc dòng và chọn cột về cho database xử lý, gọi là **query folding**. Đặt những bước này lên đầu sẽ giảm đáng kể lượng dữ liệu phải tải.

## Xem xét dữ liệu trước khi sửa

Trong tab View, bạn bật *Column quality*, *Column distribution* và *Column profile*. Ba công cụ này giúp đánh giá dữ liệu theo năm tiêu chí:

| Tiêu chí | Câu hỏi | Dấu hiệu ở UrbanCart |
|---|---|---|
| Completeness | Có thiếu giá trị không? | `city` trống ở 16 khách |
| Uniqueness | Khóa có bị lặp không? | 30 dòng đơn hàng bị lặp |
| Validity | Đúng kiểu và miền giá trị? | Ngày nhập dạng text |
| Consistency | Một thực thể có một cách viết? | `status` có 12 biến thể cho 3 trạng thái |
| Accuracy | Có khớp hệ thống gốc? | Đối chiếu số dòng và tổng tiền |

![Column quality trên customers_raw: cột city có 3% Empty](/pbi/pq-quality.webp)

Có một chi tiết dễ bỏ sót: mặc định Power Query chỉ xét 1.000 dòng đầu. Bạn bấm vào dòng chữ ở góc dưới bên trái và chọn *based on entire data set* rồi hãy kết luận.

## Ô trống không phải lúc nào cũng là lỗi

Trước khi thay hay xóa một ô trống, bạn cần biết vì sao nó trống. Cùng là null nhưng ba cột dưới đây cần ba cách xử lý khác nhau:

| Cột | Lý do trống | Xử lý |
|---|---|---|
| `discount_pct` | Đơn không có khuyến mãi | Thay bằng `0` |
| `ship_date` | Đơn bị hủy nên không giao | Giữ nguyên null |
| `city` | Khách không khai báo | Gán `Unknown` để vẫn thấy trên báo cáo |

![Các đơn trống discount_pct](/pbi/pq-missing.webp)

Cách nguy hiểm nhất là xóa cả dòng chỉ vì một cột bị trống. Khi đó bạn mất luôn doanh thu thật của đơn hàng.

## Khai báo đúng kiểu dữ liệu

File CSV chỉ chứa text, nên sau khi kết nối bạn cần kiểm tra hai việc. Thứ nhất, dòng tiêu đề đã trở thành tên cột chưa. Nếu chưa, bạn dùng *Use First Row as Headers*. Thứ hai, mỗi cột đã mang đúng kiểu chưa: số để cộng, ngày để lọc theo thời gian, còn mã khách hàng nên để text để không mất số 0 ở đầu.

![Menu chọn kiểu dữ liệu, có mục Using locale](/pbi/pq-types.webp)

Cột ngày cần cẩn thận nhất. Giá trị `03/04/2025` là ngày 3 tháng 4 theo cách viết ở Việt Nam, nhưng máy đặt theo chuẩn Mỹ sẽ đọc thành ngày 4 tháng 3. Không có lỗi nào hiện ra vì cả hai đều là ngày hợp lệ. Với loại cột này, bạn chọn *Using locale…* và khai báo định dạng gốc của file. Kết quả khi đó giống nhau trên mọi máy.

## Khử trùng lặp

*Remove duplicates* chỉ xét những cột bạn đang chọn, nên chọn sai cột sẽ xóa nhầm dữ liệu.

![Khử trùng lặp theo riêng customer_id: mỗi khách chỉ còn một đơn](/pbi/pq-one-per-customer.webp)

Xem ví dụ ba dòng này:

| order_id | customer_id | sales_amount |
|---|---|---|
| 501 | C07 | 250.000 |
| 501 | C07 | 250.000 |
| 502 | C07 | 400.000 |

Nếu chọn mọi cột, Power Query bỏ một bản của đơn 501 và tổng còn lại 650.000, đúng với thực tế. Nếu chỉ chọn `customer_id`, bảng chỉ còn một dòng 250.000 và đơn 502 biến mất. Với `orders_raw`, bạn nên chọn mọi cột để chỉ loại những dòng giống hệt nhau. Chỉ khử trùng lặp theo `order_id` khi đã biết rõ nên giữ bản ghi nào.

## Chuẩn hóa text

Power Query phân biệt hoa thường và khoảng trắng, nên `completed`, ` Completed` và `COMPLETED` là ba nhóm khác nhau.

![Một trạng thái bị tách thành nhiều nhóm](/pbi/pq-status.webp)

Thứ tự an toàn là dùng *Trim* để cắt khoảng trắng hai đầu, tiếp theo là *Capitalize Each Word* để thống nhất chữ hoa, rồi *Replace Values* để đưa về tên chuẩn, và cuối cùng mới lọc.

Khi thay `HCM` bằng `Ho Chi Minh City`, bạn nhớ bật *Match entire cell contents*. Nếu quên, `TP HCM` sẽ thành `TP Ho Chi Minh City`.

## Tách cột và tạo cột mới

*Split Column* tách một cột thành nhiều cột theo ký tự phân cách. Bạn cần chọn vị trí tách. Với tên `Tran Thi Lan`, *Left-most delimiter* tách ở dấu cách đầu tiên và cho ra `Tran` với `Thi Lan`. *Each occurrence* tách ở mọi dấu cách và cho ra ba cột. Hãy *Trim* trước khi tách, vì một dấu cách thừa ở đầu sẽ tạo ra một cột họ trống.

*Custom Column* tính giá trị mới từ các cột có sẵn, ví dụ `[quantity] * [unit_price]`. *Conditional Column* phân nhóm theo điều kiện.

![Conditional column cho price_band, hai điều kiện đang bị đặt ngược thứ tự](/pbi/pq-conditional.webp)

Các điều kiện của conditional column được xét từ trên xuống và dừng ở điều kiện đúng đầu tiên. Trong hình, một sản phẩm giá 300.000 đã thỏa `< 2.000.000` nên bị xếp vào Mid-range, và nhóm Budget không bao giờ xuất hiện. Muốn đúng, bạn đặt ngưỡng nhỏ nhất lên đầu.

## Ghép nhiều bảng bằng Append và Merge

| Thao tác | Tương đương SQL | Tác động | Ví dụ |
|---|---|---|---|
| Append | `UNION ALL` | Thêm dòng | Nối `orders_2025_q4` vào `orders_raw` |
| Merge | `JOIN` | Thêm cột | Lấy `category` từ `products` |

![Hộp thoại Merge với sáu loại join](/pbi/pq-join-kinds.webp)

Trong sáu loại join, bạn sẽ dùng hai loại nhiều nhất. Left outer giữ mọi dòng của bảng đầu, phù hợp khi cần bổ sung thông tin cho đơn hàng. Left anti trả về những dòng không khớp, rất tiện để tìm đơn hàng trỏ tới một sản phẩm không tồn tại.

Rủi ro lớn nhất khi merge là khóa ở bảng thứ hai bị lặp. Ví dụ đơn 501 trị giá 250.000 mua sản phẩm P3, mà bảng `products` lại ghi P3 hai lần. Sau khi merge, đơn 501 nằm trên hai dòng và tổng thành 500.000. Hiện tượng này gọi là **fan-out**. Để tránh, trước khi merge bạn xem *Column distribution* của khóa ở bảng thứ hai: số distinct phải bằng số unique.

## Đối chiếu số dòng trước khi nạp

| Bước | Số dòng |
|---|---|
| `orders_raw` | 2.461 |
| Sau khi khử trùng lặp | 2.431 |
| Append `orders_2025_q4` (533) | 2.964 |
| `fact_orders` trong model | 2.964 |

Bạn nên lưu bảng này trong tài liệu bàn giao. Khi có người nghi ngờ số liệu, đây là bằng chứng dễ hiểu nhất.

> [!TRY]
>
> Cột `status` có ba cách viết là `" completed"`, `"COMPLETED"` và `"Completed"`. Bạn chỉ cần đơn hoàn tất và có ba bước: Filter, Capitalize Each Word, Trim. Nên xếp theo thứ tự nào, và chuyện gì xảy ra nếu lọc `Completed` trước?

> [!ANSWER]
>
> Thứ tự đúng là Trim, rồi Capitalize Each Word, cuối cùng là Filter.
>
> Nếu lọc trước, Power Query chỉ giữ những dòng viết đúng `Completed` và bỏ hai cách viết còn lại. Không có thông báo lỗi nào, doanh thu chỉ thấp hơn thực tế. Bạn phát hiện được bằng cách so số dòng trước và sau khi lọc.

## Tóm lại

Hãy xem xét toàn bộ dữ liệu trước khi sửa, và tìm hiểu lý do của ô trống trước khi thay hoặc xóa. Chuẩn hóa text xong mới lọc và ghép bảng. Append làm bảng dài thêm, Merge làm bảng rộng thêm, và sau mỗi lần merge bạn đều nên kiểm tra lại số dòng.
