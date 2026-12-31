# Hiệu năng và bảo mật

Sáng thứ Hai, ba quản lý vùng cùng mở báo cáo của UrbanCart. Trang đầu quay vòng 20 giây. Khi số liệu hiện ra, quản lý miền Bắc nhìn thấy cả tiền thưởng của miền Nam.

Hai chuyện này chẳng liên quan gì đến nhau, nhưng lại hay bị phát hiện cùng lúc: khi báo cáo đã publish. Bài này giúp bạn kiểm tra cả hai trước lúc đó.

## 1. Đo trước khi sửa

Đừng đoán visual nào chậm. Vào **View > Performance Analyzer**, bấm **Start recording** rồi **Refresh visuals**. Với mỗi visual, bạn thấy ba con số:

| Dòng | Ý nghĩa | Nếu con số này lớn |
|---|---|---|
| DAX query | thời gian model tính kết quả | sửa measure hoặc model |
| Visual display | thời gian vẽ lên màn hình | giảm số điểm, số dòng của visual |
| Other | thời gian chờ các visual khác | giảm số visual trên trang |

Rất nhiều trang chậm chỉ vì có 25 visual. Trường hợp đó, sửa DAX cũng không giúp được bao nhiêu.

Hãy đo vài lần rồi mới kết luận. Lần đầu thường chậm hơn vì dữ liệu chưa nằm trong bộ nhớ đệm.

## 2. Giảm dung lượng model

Power BI lưu dữ liệu theo từng **cột**, và nén rất tốt khi cột có ít giá trị khác nhau. Vì vậy điều quan trọng không phải là số dòng, mà là số giá trị khác nhau trong cột.

![Số giá trị khác nhau trong mỗi cột](/lessons/pbii-performance-security/cardinality.vi.svg)

Từ đó có ba việc nên làm trước:

1. **Xóa cột không dùng.** `order_id` thường là cột tốn chỗ nhất, vì mỗi dòng một giá trị. Nếu báo cáo không hiện mã đơn và `COUNTROWS` đã đủ để đếm, hãy bỏ nó ngay trong Power Query.
2. **Tách ngày và giờ.** Cột có cả giờ, phút, giây trong một năm có thể chứa đến 31,5 triệu giá trị khác nhau. Tách ra thì còn 365 ngày và 86.400 giây. Nếu không ai xem theo giờ, bỏ luôn phần giờ.
3. **Tắt Auto date/time** ở File > Options > Data Load. Khi bật, Power BI âm thầm tạo một bảng ngày ẩn cho **mỗi** cột ngày.

## 3. Measure nhanh hơn

Ba thói quen dưới đây xử lý được phần lớn measure chậm.

**Tính một lần, dùng nhiều lần.** Nếu công thức gọi `[Revenue]` ba lần, hãy lưu nó vào biến:

```dax
Margin % =
VAR Sales = [Revenue]
VAR Cost =
    CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = "Completed" )
RETURN
    DIVIDE ( Sales - Cost, Sales )
```

**Lọc cột, không lọc cả bảng.** `FILTER ( fact_orders, … )` đi qua từng dòng với đầy đủ các cột. Điều kiện viết thẳng chỉ cần đọc đúng cột đó:

```dax
Large Quantity Orders =
CALCULATE (
    COUNTROWS ( fact_orders ),
    fact_orders[quantity] >= 3
)
```

Hai cách không phải lúc nào cũng cho cùng kết quả. Điều kiện viết thẳng **thay thế** bộ lọc đang có trên cột `quantity`, còn `FILTER` thì giữ. Thêm `KEEPFILTERS` nếu người xem có thể lọc chính cột đó.

**Đừng gọi measure trên từng dòng của bảng fact.** Công thức sau tính lại mức trung bình của khách cho mỗi đơn, tức là 3.659 lần, dù chỉ có 555 khách từng đặt hàng:

```dax
Large Orders =
COUNTROWS (
    FILTER (
        fact_orders,
        fact_orders[sales_amount]
            > 2 * CALCULATE (
                AVERAGE ( fact_orders[sales_amount] ),
                ALLEXCEPT ( fact_orders, fact_orders[customer_id] )
            )
    )
)
```

Nếu mức trung bình đó không cần đổi theo slicer, hãy tính sẵn nó thành một cột trên `dim_customer`. Model nặng thêm một chút, còn báo cáo nhẹ đi rất nhiều. Ngược lại, kết quả nào phải đổi theo lựa chọn của người xem thì bắt buộc là measure.

> [!WARNING] Sửa xong phải so lại số
>
> Measure nhanh mà sai thì tệ hơn measure chậm. Đặt bản cũ và bản mới cạnh nhau trong một bảng, kiểm tra từng dòng và cả dòng Total rồi mới xóa bản cũ. Web này chỉ chấm con số. Tốc độ thì bạn phải tự đo bằng Performance Analyzer trên máy mình.

## 4. Row-level security: ai được xem dòng nào

Ẩn trang hay đặt sẵn slicer không phải là bảo mật, vì người xem vẫn lấy được dữ liệu bằng cách khác, chẳng hạn Export data. **Row-level security (RLS)** lọc dữ liệu ngay trong model, trước khi nó tới tay người xem.

**RLS tĩnh**: mỗi vùng một vai trò. Vào **Modeling > Manage roles**, tạo vai trò "North" và viết điều kiện trên `dim_customer`:

```dax
[region] = "North"
```

Cách này dễ hiểu nhưng khó giữ. Có 30 vùng thì phải có 30 vai trò, và mỗi lần đổi quản lý lại phải sửa.

**RLS động**: chỉ một vai trò, còn ai được xem vùng nào thì ghi trong bảng `user_access`. `USERPRINCIPALNAME ()` trả về e-mail của người đang đăng nhập:

```dax
[region]
    IN CALCULATETABLE (
        VALUES ( user_access[region] ),
        user_access[email] = USERPRINCIPALNAME ()
    )
```

![Bộ lọc của RLS động đi từ e-mail tới đơn hàng](/lessons/pbii-performance-security/rls.vi.svg)

Đổi người phụ trách giờ chỉ là sửa một dòng dữ liệu. Vì bảng này quyết định ai xem được gì, hãy kiểm tra nó kỹ như kiểm tra số liệu:

| email | Vùng | Phần doanh thu 2025 được xem |
|---|---|---|
| an.nguyen | cả bốn vùng | 100,0% |
| quang.le | North, South | 72,4% |
| lan.pham | North | 37,4% |
| thu.ho | South | 35,0% |
| minh.do | Central | 24,9% |

Vùng Unknown có 41,7 triệu và chỉ một người xem được. Khi các quản lý cộng số của mình lại mà không khớp với tổng công ty, đây là lý do.

Trước khi publish, hãy làm đủ ba bước:

1. **Modeling > View as**: chọn vai trò, nhập e-mail của vài người, kể cả một người **không** có trong bảng. Người đó không được thấy gì.
2. Sau khi publish, vào **Security** của semantic model trên Power BI Service để gán người vào vai trò.
3. Kiểm tra quyền trong workspace. RLS chỉ áp dụng cho người có vai trò **Viewer**. Admin, Member và Contributor vẫn thấy toàn bộ dữ liệu.

Nếu một người nằm trong hai vai trò, họ thấy phần gộp của cả hai, không phải phần giao.

## 5. Incremental refresh

Mỗi đêm, UrbanCart nạp lại toàn bộ đơn từ năm 2024, dù đơn cũ hầu như không đổi. **Incremental refresh** chia bảng theo thời gian và chỉ nạp lại phần gần đây:

1. Trong Power Query, tạo hai parameter kiểu Date/Time tên là `RangeStart` và `RangeEnd`. Tên phải viết đúng như vậy.
2. Lọc cột ngày: lớn hơn **hoặc bằng** `RangeStart`, và **nhỏ hơn** `RangeEnd`. Chỉ một bên có dấu bằng, nếu không đơn nằm đúng ranh giới sẽ bị nạp hai lần.
3. Bấm phải vào bảng, chọn **Incremental refresh**, rồi đặt chẳng hạn: lưu 3 năm, nạp lại 10 ngày gần nhất.

Lần refresh đầu tiên trên Service vẫn lâu vì phải nạp hết, từ lần sau mới nhanh. Hãy chọn số ngày đủ dài để bắt được những thay đổi muộn. Nếu khách được trả hàng trong 30 ngày mà bạn chỉ nạp lại 10 ngày, các đơn trả muộn sẽ không bao giờ được cập nhật.

Tính năng này cần nguồn dữ liệu biết lọc giúp bạn, như SQL Server hay PostgreSQL. Với file Excel hoặc CSV thì gần như không có lợi.

> [!TRY]
>
> Bạn cấu hình RLS động, dùng View as và thấy đúng. Sau khi publish, một quản lý vùng báo rằng họ vẫn thấy cả bốn vùng. Bạn kiểm tra điều gì trước?

> [!ANSWER]
>
> Kiểm tra vai trò của người đó trong **workspace**. Rất có thể họ là Member hoặc Contributor, và RLS không áp dụng cho những vai trò này. Chuyển họ sang Viewer, hoặc chia sẻ báo cáo qua một app thay vì cho vào workspace.
>
> Nếu họ đã là Viewer, hãy xem bảng `user_access` có dòng nào ghi e-mail của họ với cả bốn vùng không, và họ có nằm thêm trong một vai trò khác rộng hơn không.

## Tóm lại

Đo bằng Performance Analyzer rồi mới sửa. Bỏ cột không dùng, giảm số giá trị khác nhau, và đừng tính lại cùng một thứ trên từng dòng. Với bảo mật, slicer không phải là khóa. Hãy dùng RLS, thử với cả người không có quyền, và nhớ rằng nó chỉ áp dụng cho Viewer.
