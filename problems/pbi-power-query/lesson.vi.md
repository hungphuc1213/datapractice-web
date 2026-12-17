# Get Data & Power Query

Dữ liệu thực tế hiếm khi sạch: số bị lưu thành text, tên gõ lẫn chữ hoa chữ thường, một thành phố có năm cách viết, đơn hàng bị xuất trùng. **Power Query** là nơi bạn xử lý tất cả những thứ đó *một lần*: mỗi thao tác được ghi lại thành một bước (Applied Steps) và tự chạy lại mỗi khi bấm Refresh với dữ liệu mới. Chủ đề này dùng các bảng thô của UrbanCart: `orders_raw`, `orders_2025_q4`, `customers_raw`, `products`.

## Bài 4. Kết nối Excel và CSV

*Trên web của khóa, bước **Source** thay cho Get data: các bảng đã được nạp sẵn, bạn chỉ chọn bảng bắt đầu.*

| Nguồn | Cách kết nối |
|---|---|
| File CSV / TXT | **Home → Get data → Text/CSV** |
| File Excel | **Home → Get data → Excel workbook**, rồi tích sheet hoặc table cần lấy trong **Navigator** |

Sau khi chọn file, Power BI mở cửa sổ xem trước với hai nút:

- **Load**: nạp thẳng vào mô hình. Chỉ dùng khi dữ liệu đã sạch.
- **Transform Data**: mở Power Query Editor để làm sạch trước. Đây là lựa chọn mặc định của DA.

Trong Power Query Editor:

- **Queries** (bên trái): mỗi bảng là một query.
- **Applied Steps** (bên phải): danh sách bước. Bấm vào một bước để xem dữ liệu tại thời điểm đó; bấm dấu ✕ để xóa bước.
- Với file CSV, Power Query tự thêm ba bước: *Source*, *Promoted Headers* (dòng đầu thành tên cột) và *Changed Type* (đoán kiểu dữ liệu).

> **[Ảnh cần chụp]** Power Query Editor với `orders_raw.csv`: khoanh vùng Queries, Applied Steps và thanh trạng thái `10 COLUMNS, 999+ ROWS`.

**Lưu ý về số dòng:** Power Query chỉ xem trước 1.000 dòng, nên thanh trạng thái ghi `999+ ROWS`. Muốn biết tổng số dòng: Duplicate query → **Transform → Count Rows**, hoặc **Close & Apply** rồi xem góc dưới của Table view.

## Bài 5. Kiểu dữ liệu và profiling

Biểu tượng bên trái tên cột cho biết kiểu dữ liệu: `ABC` (Text), `123` (Whole Number), `1.2` (Decimal), lịch (Date), `ABC/123` (Any: chưa xác định). Sai kiểu dữ liệu là nguồn lỗi số một: cột số mà là Text thì không cộng được, cột ngày mà là Text thì không lọc theo năm được.

Đổi kiểu: bấm biểu tượng ở tiêu đề cột và chọn kiểu mới. Với ngày tháng viết theo kiểu Việt Nam (`31/12/2025`), dùng **Using Locale...** và chọn *Vietnamese (Vietnam)*.

**Profiling** cho biết chất lượng từng cột (tab **View**):

| Tùy chọn | Cho biết |
|---|---|
| **Column quality** | Tỷ lệ *Valid*, *Error*, *Empty* |
| **Column distribution** | Số giá trị *distinct* (khác nhau) và *unique* (chỉ xuất hiện một lần) |
| **Column profile** | Thống kê chi tiết của cột đang chọn: min, max, số giá trị trống... |

**Quan trọng:** mặc định profiling chỉ tính trên **1.000 dòng đầu**. Bấm vào dòng chữ *Column profiling based on top 1000 rows* ở góc dưới trái và chọn **based on entire data set** để có số liệu đúng.

> **[Ảnh cần chụp]** Cột `status` của `orders_raw.csv` với Column quality + Column distribution bật, và menu chọn *entire data set*.

Power Query so sánh text **chính xác từng ký tự**: `Completed`, `completed` và ` Completed ` là ba giá trị khác nhau. Profiling giúp bạn phát hiện điều này trước khi nó làm sai báo cáo.

## Bài 6. Làm sạch dữ liệu

Các thao tác dùng nhiều nhất (tab **Home** và **Transform**):

| Thao tác | Ở đâu | Dùng khi |
|---|---|---|
| **Choose Columns / Remove Columns** | Home | Bỏ cột không dùng |
| **Rename** | Double-click tiêu đề | Đặt tên cột rõ nghĩa |
| **Filter rows** | Mũi tên ở tiêu đề cột | Giữ / bỏ dòng theo điều kiện |
| **Replace Values** | Transform | Thay một giá trị bằng giá trị khác (kể cả `null`) |
| **Trim** | Transform → Format | Xóa khoảng trắng ở **đầu và cuối** text |
| **Clean** | Transform → Format | Xóa ký tự không in được (xuống dòng, tab) |
| **Capitalize Each Word** | Transform → Format | Viết hoa chữ đầu mỗi từ: `NGUYEN minh anh` → `Nguyen Minh Anh` |
| **Remove Duplicates** | Home → Remove Rows | Xóa dòng trùng |

Ba điểm hay sai:

1. **Remove Duplicates xét các cột đang chọn.** Chọn tất cả các cột (Ctrl+A ở tiêu đề) để xóa dòng trùng hoàn toàn. Nếu chỉ chọn `customer_id`, Power Query giữ đúng một đơn cho mỗi khách.
2. **Replace Values và *Match entire cell contents*.** Khi thay `HCM` bằng `Ho Chi Minh City`, hãy tích *Match entire cell contents* (trong *Advanced options*), nếu không chữ `HCM` nằm trong `TP HCM` cũng bị thay.
3. **Làm sạch trước, lọc sau.** Lọc `status = Cancelled` trước khi Trim và Capitalize thì chỉ giữ được một trong nhiều cách viết.

Thứ tự các bước rất quan trọng: Power Query chạy Applied Steps từ trên xuống. Bạn có thể kéo một bước lên / xuống, nhưng hãy kiểm tra lại kết quả sau khi đổi.

## Bài 7. Tạo cột mới

**Split Column** (Home → Split Column → By Delimiter): tách một cột text thành nhiều cột.

| Tùy chọn | `Nguyen Minh Anh` tách theo dấu cách |
|---|---|
| Left-most delimiter | `Nguyen` · `Minh Anh` |
| Right-most delimiter | `Nguyen Minh` · `Anh` |
| Each occurrence of the delimiter | `Nguyen` · `Minh` · `Anh` |

**Custom Column** (Add Column → Custom Column): viết công thức M dùng các cột khác, đặt tên cột trong ngoặc vuông:

```m
= [list_price] - [unit_cost]
```

Sau khi tạo, đổi kiểu dữ liệu của cột mới (custom column mặc định là *Any*).

**Conditional Column** (Add Column → Conditional Column): tạo cột theo điều kiện, giống IF lồng nhau nhưng làm bằng giao diện. Các điều kiện được xét **từ trên xuống**, điều kiện đúng đầu tiên thắng, nên đặt điều kiện chặt nhất lên trước.

> **[Ảnh cần chụp]** Hộp thoại Conditional Column với ba nhánh `Budget` / `Mid-range` / `Premium`.

## Bài 8. Merge & Append

Hai cách kết hợp bảng:

| | **Merge Queries** | **Append Queries** |
|---|---|---|
| Tương đương | JOIN trong SQL / XLOOKUP | UNION ALL / dán nối tiếp |
| Kết quả | Thêm **cột** từ bảng khác theo cột khóa | Thêm **dòng** của bảng khác bên dưới |
| Ví dụ UrbanCart | Đơn hàng + category từ `products.csv` | `orders_raw.csv` + `orders_2025_q4.csv` |

**Merge** (Home → Merge Queries): chọn bảng thứ hai, bấm cột khóa ở cả hai bảng, chọn *Join Kind*:

- **Left Outer** (mặc định): giữ mọi dòng của bảng thứ nhất. Dùng nhiều nhất.
- **Inner**: chỉ giữ các dòng khớp ở cả hai bảng.
- **Left Anti**: các dòng của bảng thứ nhất **không** có trong bảng thứ hai (tìm dữ liệu "mồ côi").

Sau khi merge, cột mới chứa cả một bảng: bấm biểu tượng expand (hai mũi tên) để chọn cột cần lấy, và bỏ tích *Use original column name as prefix* cho tên gọn.

**Append** (Home → Append Queries → *as New*): xếp chồng dòng theo **tên cột**. Hai bảng nên có cùng tên cột; cột chỉ có ở một bảng sẽ để trống (`null`) ở các dòng của bảng kia.

> **[Ảnh cần chụp]** Hộp thoại Merge Queries giữa đơn hàng quý 4 và products, chọn Left Outer, dòng thông báo số dòng khớp ở cuối hộp thoại.

## Làm bài Power Query trên web

Trình xây query của khóa dùng đúng tên các bước của Power Query Editor:

1. Bước **Source** chọn bảng bắt đầu (tương đương Get data + Navigator).
2. **Thêm bước…** để chọn thao tác: Choose Columns, Trim, Replace Values, Filter Rows, Split Column, Custom Column, Conditional Column, Merge Queries, Append Queries, Group By...
3. Mỗi bước có các ô giống hộp thoại trong Power BI (cột, điều kiện, giá trị, *Match entire cell contents*...). Dùng mũi tên để đổi thứ tự bước, thùng rác để xóa.
4. **Chạy thử** để xem bảng sau bước cuối cùng trên dữ liệu của Test 1. Bảng nguồn xem ở tab **Data**.
5. **Nộp bài** khi bảng đã đúng các cột đề yêu cầu.

Custom Column dùng công thức với tên cột trong ngoặc vuông: `[list_price] - [unit_cost]`, `[first_name] & " " & [last_name]`.
