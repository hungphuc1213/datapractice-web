# Data modeling nâng cao

Tháng nào giám đốc tài chính cũng hỏi UrbanCart cùng một câu: "Có đạt chỉ tiêu không?" Doanh thu nằm trong `fact_orders`, mỗi đơn một dòng. Chỉ tiêu nằm trong `fact_target`, mỗi tháng và mỗi vùng một dòng. Hai bảng khác mức chi tiết, và không bảng nào là dimension của bảng kia.

Star schema với một bảng fact đã đủ cho khóa Fundamentals. Bài này xử lý bốn tình huống thường gặp ngay sau đó: hai bảng fact, hai cột ngày, quan hệ nhiều-nhiều và giá thay đổi theo thời gian.

## 1. Hai bảng fact gặp nhau ở dimension

Không nối `fact_orders` trực tiếp với `fact_target`. Cả hai cùng nối tới `dim_date`, và một bộ lọc tháng sẽ đi xuống cả hai bảng.

![Hai bảng fact dùng chung dim_date](/lessons/pbii-data-modeling/two-facts.vi.svg)

Nhờ vậy measure rất ngắn:

```dax
Target = SUM ( fact_target[target_amount] )

Achievement % = DIVIDE ( [Revenue], [Target] )
```

Hãy để ý mức chi tiết. `fact_target` chỉ có một ngày đại diện cho mỗi tháng. Nếu đặt ngày lên trục, toàn bộ chỉ tiêu tháng 1 dồn vào ngày 1/1 và 30 ngày còn lại để trống. Báo cáo có chỉ tiêu theo tháng thì chi tiết nhất cũng chỉ nên xem tới tháng.

### Khi thiếu quan hệ: TREATAS

Phần *vùng* khó hơn. `dim_customer[region]` lặp lại ở nhiều khách nên không thể đứng ở phía "một" của quan hệ. Nếu đặt `region` lên hàng, mọi vùng đều hiện chỉ tiêu của cả công ty. `TREATAS` lấy danh sách giá trị đang được lọc ở một cột và áp nó lên cột khác, như thể có quan hệ:

```dax
Target by Region =
CALCULATE (
    SUM ( fact_target[target_amount] ),
    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )
)
```

Vùng `Unknown` có doanh thu nhưng không có chỉ tiêu, nên ô Target để trống. Đó là kết quả đúng.

Nếu nhiều báo cáo cần vùng, cách bền hơn là tạo bảng `dim_region` có mỗi vùng một dòng. `TREATAS` hợp khi bạn chưa thể sửa model.

## 2. Hai cột ngày, một bảng Date

Phòng bán hàng tính doanh thu theo ngày đặt, phòng giao nhận tính theo ngày giao. Giữa hai bảng chỉ có **một** quan hệ được hoạt động (active) tại một thời điểm. Quan hệ thứ hai, `ship_date` → `date`, vẫn tồn tại nhưng ở trạng thái inactive, vẽ bằng nét đứt. Measure nào cần thì bật nó lên:

```dax
Shipped Revenue =
CALCULATE (
    [Revenue],
    USERELATIONSHIP ( fact_orders[ship_date], dim_date[date] )
)
```

Trong tháng 12/2025, doanh thu theo ngày đặt là 156.540.900 còn theo ngày giao là 148.138.650. Trong số này có 21.575.500 đồng thuộc các đơn đặt cuối tháng 12 nhưng sang tháng 1/2026 mới giao. Cả hai con số đều đúng, nên tên measure phải nói rõ nó tính theo ngày nào.

## 3. Quan hệ nhiều-nhiều và bảng bridge

Một khách có thể mang nhiều nhãn: `Newsletter`, `Loyalty Club`… và một nhãn thuộc về nhiều khách. Mối quan hệ này cần thêm một bảng ở giữa, mỗi dòng là một cặp khách – nhãn.

![Bộ lọc dừng lại ở bảng bridge](/lessons/pbii-data-modeling/bridge.vi.svg)

Khi chọn nhãn `Newsletter`, bộ lọc đi được tới bridge rồi dừng, vì quan hệ chỉ lọc từ phía một sang phía nhiều. Kết quả là nhãn nào cũng hiện doanh thu của toàn công ty. Bạn đưa bảng bridge vào `CALCULATE` để bộ lọc đi tiếp:

```dax
Tagged Revenue = CALCULATE ( [Revenue], bridge_customer_tag )
```

Khách mang hai nhãn có mặt ở cả hai dòng. Bốn dòng cộng lại không ra tổng doanh thu:

| Nhãn | Tỷ trọng doanh thu |
|---|---|
| Newsletter | 41,2% |
| Loyalty Club | 32,8% |
| Student | 14,0% |
| Corporate Gift | 11,6% |

Bốn tỷ trọng này cộng lại được 99,6%, trông như gần đủ 100%. Đó chỉ là trùng hợp: 155 khách bị tính nhiều hơn một lần, còn 173 khách không có nhãn nào thì không được tính. Đừng vẽ biểu đồ tròn từ bảng này.

> [!WARNING] Cẩn thận với quan hệ hai chiều
>
> Bật *Cross filter direction: Both* cũng khiến bộ lọc đi qua bridge. Nhưng cài đặt này ảnh hưởng tới mọi measure, có thể làm model chậm và tạo ra nhiều đường lọc mâu thuẫn. Để `CALCULATE` hoặc `CROSSFILTER` trong đúng measure cần dùng thì dễ kiểm soát hơn.

## 4. Giá vốn thay đổi theo thời gian

`dim_product` chỉ lưu giá vốn hiện tại. Nếu dùng nó cho đơn từ năm 2024, bạn đang lấy giá của hôm nay để tính lãi của quá khứ.

![Ba mức giá vốn của một sản phẩm](/lessons/pbii-data-modeling/cost-history.vi.svg)

Bảng `cost_history` lưu mỗi mức giá trên một dòng, kèm `valid_from` và `valid_to`. Đây là cách lưu **slowly changing dimension loại 2**. Với mỗi đơn, bạn tìm dòng có hiệu lực vào ngày đặt:

```dax
fact_orders[cost_at_order] =
VAR ThisProduct = fact_orders[product_id]
VAR ThisDate = fact_orders[order_date]
RETURN
    fact_orders[quantity]
        * MAXX (
            FILTER (
                cost_history,
                cost_history[product_id] = ThisProduct
                    && cost_history[valid_from] <= ThisDate
                    && cost_history[valid_to] >= ThisDate
            ),
            cost_history[unit_cost]
        )
```

Mỗi đơn khớp với đúng một dòng, nên `MAXX` ở đây chỉ để lấy giá trị đó ra. Biên lợi nhuận của Electronics là 34,7% khi dùng giá vốn lúc đặt và 29,3% khi dùng giá vốn hiện tại. Chênh lệch 5,4 điểm phần trăm đủ để thay đổi một quyết định về giá bán.

> [!TRY]
>
> Bảng `fact_budget` có ngân sách theo tháng và theo `category`. Bạn đặt `dim_product[category]` lên hàng, `Budget = SUM ( fact_budget[amount] )` hiện cùng một số ở mọi dòng. Vì sao, và sửa thế nào mà không đổi model?

> [!ANSWER]
>
> `fact_budget` không có quan hệ với `dim_product`, vì `category` lặp lại ở nhiều sản phẩm. Bộ lọc của dòng không tới được bảng ngân sách.
>
> ```dax
> Budget =
> CALCULATE (
>     SUM ( fact_budget[amount] ),
>     TREATAS ( VALUES ( dim_product[category] ), fact_budget[category] )
> )
> ```

## Tóm lại

Các bảng fact nói chuyện với nhau qua dimension chung. `USERELATIONSHIP` bật một quan hệ inactive, `TREATAS` thay cho một quan hệ không tạo được, bảng bridge xử lý nhiều-nhiều. Khi thấy mọi dòng cùng một con số, việc đầu tiên cần làm là lần theo đường đi của bộ lọc trong model.
