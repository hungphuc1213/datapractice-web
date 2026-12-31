# scripts/authoring/gen_pbii_quizzes.py
"""Quizzes of Intermediate Power BI: two per topic, five A-D questions each.

    python scripts/authoring/gen_pbii_quizzes.py      # writes problems/pbii-*/quizzes/<topic>-quiz-N.yaml

q(prompt, prompt_vi, options, why, why_vi, image)   options = [(en, vi) or same text, ...], the FIRST one is right
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
PQ, DM, CT = "pbii-power-query", "pbii-data-modeling", "pbii-context-transition"
CP, TI, IR, PS = "pbii-customer-product", "pbii-time-intelligence", "pbii-interactive-reports", "pbii-performance-security"
CAP = "pbii-capstone"

# Only pictures that do NOT show the answer (the lesson figures explain it, so most of them cannot be reused).
# name -> (path, alt, alt_vi); figures of the lessons also have a Vietnamese picture
FIG = {
    "unpivot": (PQ, "Unpivot turns month columns into rows", "Unpivot chuyển các cột tháng thành dòng"),
    "group-first": (PQ, "Order UC100047 merged before and after Group By", "Đơn UC100047 khi merge trước và sau Group By"),
}
SHOT = {
    "pq-join-kinds": ("Merge dialog with six join kinds", "Hộp thoại Merge với sáu kiểu join"),
    "pq-status": ("Number of rows for each value of status", "Số dòng của từng giá trị status"),
    "relationship": ("A relationship selected in Model view", "Một relationship đang được chọn trong Model view"),
}


def q(prompt: str, prompt_vi: str, options: list[Any], why: str, why_vi: str, image: str = "") -> dict[str, Any]:
    pairs = [(o, o) if isinstance(o, str) else o for o in options]
    assert len(pairs) == 4, prompt
    shift = len(prompt) % 4  # the key is not always A in the files; the API shuffles per learner anyway
    shown = pairs[-shift:] + pairs[:-shift] if shift else pairs
    d: dict[str, Any] = {"prompt": prompt, "prompt_vi": prompt_vi}
    if image in FIG:
        topic, alt, alt_vi = FIG[image]
        d |= {"image": f"/lessons/{topic}/{image}.svg", "image_vi": f"/lessons/{topic}/{image}.vi.svg", "image_alt": alt, "image_alt_vi": alt_vi}
    elif image:
        d |= {"image": f"/pbi/{image}.webp", "image_alt": SHOT[image][0], "image_alt_vi": SHOT[image][1]}
    return d | {"options": [o[0] for o in shown], "options_vi": [o[1] for o in shown], "answer": shown.index(pairs[0]), "explanation": why, "explanation_vi": why_vi}


QUIZZES: dict[str, list[tuple[str, str, list[dict[str, Any]]]]] = {
    PQ: [
        ("Quick check: the shape of a table", "Kiểm tra nhanh: hình dạng của bảng", [
            q("A table has 5 stores in rows and 6 month columns, with no empty cells. How many rows does it have after the months are unpivoted?",
              "Bảng có 5 cửa hàng theo dòng và 6 cột tháng, không ô nào trống. Sau khi unpivot các cột tháng, bảng có bao nhiêu dòng?",
              ["30", "11", "6", "5"], "Every month cell becomes one row: 5 × 6 = 30.", "Mỗi ô tháng thành một dòng: 5 × 6 = 30.", "unpivot"),
            q("The file gains one more month column every month. You want the step to keep working without edits. What do you do?",
              "Mỗi tháng file có thêm một cột tháng mới. Bạn muốn bước xử lý vẫn chạy đúng mà không phải sửa. Bạn làm gì?",
              [("Select the columns to keep and use Unpivot Other Columns", "Chọn các cột cần giữ rồi dùng Unpivot Other Columns"), ("Select the current months and use Unpivot Only Selected Columns", "Chọn các tháng hiện có rồi dùng Unpivot Only Selected Columns"),
               ("Use Pivot Column on the region", "Dùng Pivot Column trên cột region"), ("Add a Custom Column for every month", "Thêm một Custom Column cho từng tháng")],
              "The step then names only the stable columns. Anything else, including a new month, is unpivoted.", "Khi đó bước này chỉ ghi tên các cột cố định. Mọi cột khác, kể cả tháng mới, đều được xoay."),
            q("`status` contains `Completed`, `COMPLETED` and `Completed ` with a trailing space. You pivot this column without cleaning it. What happens?",
              "`status` có `Completed`, `COMPLETED` và `Completed ` thừa dấu cách ở cuối. Bạn pivot cột này khi chưa làm sạch. Chuyện gì xảy ra?",
              [("The same status is spread over three columns", "Cùng một trạng thái bị chia ra ba cột"), ("Power Query merges the three spellings", "Power Query tự gộp ba cách viết"),
               ("The step stops with an error", "Bước này báo lỗi và dừng"), ("Only the first spelling is kept", "Chỉ giữ lại cách viết đầu tiên")],
              "Pivot makes one column per distinct value, and Power Query is case-sensitive. Trim and capitalise first.", "Pivot tạo một cột cho mỗi giá trị khác nhau, và Power Query phân biệt chữ hoa, chữ thường. Hãy Trim và chuẩn hóa chữ hoa trước.", "pq-status"),
            q("Which join kind lists the customers who have no order in 2026? `dim_customer` is the first table.",
              "Kiểu join nào liệt kê những khách không có đơn trong năm 2026? `dim_customer` là bảng thứ nhất.",
              ["Left Anti", "Left Outer", "Inner", "Right Anti"], "Left Anti keeps the rows of the first table without a match. Right Anti would list orders without a customer.",
              "Left Anti giữ các dòng của bảng thứ nhất không có dòng khớp. Right Anti sẽ liệt kê các đơn không có khách.", "pq-join-kinds"),
            q("Why does Fill Down on `warehouse` come before any sorting?", "Vì sao phải Fill Down cột `warehouse` trước khi sắp xếp?",
              [("An empty cell takes the value above it, so the original order matters", "Ô trống lấy giá trị ở ngay phía trên, nên thứ tự gốc rất quan trọng"), ("Sorting deletes the empty cells", "Sắp xếp sẽ xóa các ô trống"),
               ("Fill Down only works on the first step", "Fill Down chỉ chạy được ở bước đầu tiên"), ("Sorting changes the data type to text", "Sắp xếp đổi kiểu dữ liệu sang text")],
              "After a sort, the row above may belong to a different warehouse.", "Sau khi sắp xếp, dòng phía trên có thể thuộc về kho khác."),
        ]),
        ("Case: refunds and stock", "Tình huống: hoàn tiền và tồn kho", [
            q("Order UC100047 was sold for 357,000 and refunded in two payments. `refunds` is merged with `fact_orders` without a Group By. What is the sum of `sales_amount` for this order?",
              "Đơn UC100047 bán 357.000 và được hoàn tiền hai lần. Bạn merge `refunds` với `fact_orders` mà không Group By. Tổng `sales_amount` của đơn này là bao nhiêu?",
              [("714,000", "714.000"), ("357,000", "357.000"), ("178,500", "178.500"), "0"], "Each payment row brings the full sales amount, so it is counted twice.", "Mỗi dòng hoàn tiền mang theo toàn bộ giá trị bán, nên bị tính hai lần."),
            q("Refunds total 114.6 million. Merging straight away shows sales of 217.1 million, grouping first shows 141.9 million. Which refund rate do you report?",
              "Tổng tiền hoàn là 114,6 triệu. Merge ngay cho doanh số 217,1 triệu, Group By trước cho 141,9 triệu. Bạn báo cáo tỷ lệ hoàn nào?",
              [("80.8%", "80,8%"), ("52.8%", "52,8%"), ("66.8%", "66,8%"), ("19.2%", "19,2%")], "114.6 / 141.9 = 80.8%. The 217.1 million counts orders with two payments twice.", "114,6 / 141,9 = 80,8%. Con số 217,1 triệu tính hai lần những đơn được hoàn hai đợt."),
            q("January stock adds up to 13,252 units, the warehouse team says 6,626. What do you check first?",
              "Tồn kho tháng 1 cộng ra 13.252, đội kho nói là 6.626. Bạn kiểm tra gì trước?",
              [("Whether the Total rows are still in the table", "Các dòng Total có còn trong bảng không"), ("Whether the month is stored as text", "Tháng có đang lưu dạng text không"),
               ("Whether a warehouse is missing", "Có thiếu kho nào không"), ("Whether the report needs a refresh", "Báo cáo có cần refresh không")],
              "Exactly twice as much: the details and their total were both added.", "Cao đúng gấp đôi: cả chi tiết lẫn dòng tổng đều được cộng vào."),
            q("For a customer profile you need the date of the latest order. Which Group By operation gives it?", "Để lập hồ sơ khách hàng, bạn cần ngày mua gần nhất. Phép tính nào của Group By cho kết quả này?",
              [("Max of `order_date`", "Max của `order_date`"), ("Count Rows", "Count Rows"), ("Min of `order_date`", "Min của `order_date`"), ("Sum of `order_date`", "Sum của `order_date`")],
              "The latest date is the largest one. Min gives the first purchase.", "Ngày gần nhất là ngày lớn nhất. Min cho ngày mua đầu tiên."),
            q("Which check proves that an unpivot lost no target amount?", "Phép kiểm tra nào chứng minh bước unpivot không làm mất chỉ tiêu?",
              [("The sum of Value equals the sum of all month cells before", "Tổng của Value bằng tổng mọi ô tháng trước đó"), ("The number of rows is unchanged", "Số dòng không đổi"),
               ("The number of columns is unchanged", "Số cột không đổi"), ("Attribute contains no duplicates", "Attribute không có giá trị trùng")],
              "Rows and columns are supposed to change. The total amount is not.", "Số dòng và số cột đương nhiên thay đổi. Tổng tiền thì không được đổi.", "unpivot"),
        ]),
    ],
    DM: [
        ("Quick check: the path of a filter", "Kiểm tra nhanh: đường đi của bộ lọc", [
            q("`fact_orders` holds orders, `fact_target` holds monthly targets. How should they be connected?", "`fact_orders` chứa đơn hàng, `fact_target` chứa chỉ tiêu tháng. Nên nối hai bảng thế nào?",
              [("Both to `dim_date`, not to each other", "Cả hai nối tới `dim_date`, không nối với nhau"), ("Directly, from `order_date` to `month_start`", "Nối trực tiếp `order_date` với `month_start`"),
               ("Merge them into one table", "Merge thành một bảng"), ("With a bidirectional relationship on region", "Bằng quan hệ hai chiều theo region")],
              "Fact tables share dimensions. A filter on the month then reaches both.", "Các bảng fact dùng chung dimension. Khi đó bộ lọc tháng tới được cả hai bảng."),
            q("How many active relationships can link `fact_orders` and `dim_date` directly?", "Giữa `fact_orders` và `dim_date` có thể có trực tiếp bao nhiêu quan hệ đang active?",
              [("One", "Một"), ("Two, one per date column", "Hai, mỗi cột ngày một quan hệ"), ("As many as there are date columns", "Bao nhiêu cột ngày thì bấy nhiêu"), ("None", "Không có")],
              "Other relationships may exist, but they stay inactive until a measure uses `USERELATIONSHIP`.", "Có thể có thêm quan hệ khác nhưng ở trạng thái inactive, cho tới khi measure gọi `USERELATIONSHIP`.", "relationship"),
            q("What does `USERELATIONSHIP` do?", "`USERELATIONSHIP` làm gì?",
              [("Activates an existing relationship during one CALCULATE", "Kích hoạt một quan hệ có sẵn trong phạm vi một CALCULATE"), ("Creates a new relationship in the model", "Tạo một quan hệ mới trong model"),
               ("Makes a relationship bidirectional", "Biến quan hệ thành hai chiều"), ("Removes all filters from the Date table", "Gỡ mọi bộ lọc trên bảng Date")],
              "The relationship must already exist, usually as an inactive one.", "Quan hệ đó phải có sẵn trong model, thường ở trạng thái inactive."),
            q("Every tag shows the revenue of the whole company. Which formula fixes it?", "Nhãn nào cũng hiện doanh thu của toàn công ty. Công thức nào sửa được?",
              ["`CALCULATE ( [Revenue], bridge_customer_tag )`", "`CALCULATE ( [Revenue], ALL ( dim_tag ) )`", "`SUM ( fact_orders[sales_amount] )`", "`CALCULATE ( [Revenue], ALL ( bridge_customer_tag ) )`"],
              "The bridge rows left by the tag filter the customers, and the customers filter the orders.", "Các dòng bridge còn lại sau khi lọc nhãn sẽ lọc khách hàng, rồi khách hàng lọc đơn."),
            q("When is `TREATAS` the right tool?", "Khi nào nên dùng `TREATAS`?",
              [("A filter must reach a table without a relationship", "Cần đưa bộ lọc tới một bảng không có quan hệ"), ("A column contains duplicate rows", "Một cột có nhiều dòng trùng"),
               ("The Date table has gaps", "Bảng Date bị thiếu ngày"), ("A total must equal the sum of its rows", "Dòng tổng phải bằng tổng các dòng")],
              "It applies the values of one column as a filter on another.", "Hàm này lấy giá trị của một cột làm bộ lọc cho cột khác."),
        ]),
        ("Case: target, tags and cost", "Tình huống: chỉ tiêu, nhãn và giá vốn", [
            q("The Target column shows the same amount for every region. What is the most likely cause?", "Cột Target hiện cùng một số ở mọi vùng. Nguyên nhân nào hợp lý nhất?",
              [("The filter on region does not reach `fact_target`", "Bộ lọc region không tới được `fact_target`"), ("All regions have the same target", "Các vùng có chỉ tiêu bằng nhau"),
               ("The measure needs DIVIDE", "Measure thiếu DIVIDE"), ("The column is formatted as text", "Cột đang ở định dạng text")],
              "Identical numbers on every row mean the row does not filter the table behind the measure.",
              "Mọi dòng cùng một số nghĩa là dòng không lọc được bảng mà measure dùng."),
            q("The revenue shares of the four tags add up to 99.6%. What can you conclude?", "Tỷ trọng doanh thu của bốn nhãn cộng lại được 99,6%. Bạn kết luận được gì?",
              [("Nothing: customers can count several times or not at all", "Chưa kết luận được gì: có khách bị tính nhiều lần, có khách không được tính"), ("0.4% of customers have no tag", "0,4% khách không có nhãn"),
               ("The tags split revenue almost completely", "Bốn nhãn chia gần hết doanh thu"), ("The measure has a rounding error", "Measure bị lỗi làm tròn")],
              "155 customers carry several tags and 173 carry none. The two effects happen to cancel out.", "155 khách mang nhiều nhãn, 173 khách không có nhãn nào. Hai ảnh hưởng này tình cờ bù cho nhau."),
            q("The unit cost of P001 is 645,000 until 30 October 2024, 759,000 until 29 June 2025 and 883,000 since then. Which cost belongs to an order of 16 February 2024?",
              "Giá vốn của P001 là 645.000 đến 30/10/2024, 759.000 đến 29/6/2025 và 883.000 từ đó tới nay. Đơn đặt ngày 16/2/2024 dùng giá vốn nào?",
              [("645,000", "645.000"), ("759,000", "759.000"), ("883,000", "883.000"), ("The average of the three", "Trung bình của ba mức")],
              "The row that was valid on the order date counts, not today's cost.", "Phải lấy dòng có hiệu lực vào ngày đặt, không phải giá hôm nay."),
            q("Costs have risen since 2024. What happens to the margin of 2024 if you use the current cost?", "Giá vốn đã tăng từ năm 2024. Nếu dùng giá vốn hiện tại, biên lợi nhuận năm 2024 sẽ ra sao?",
              [("It looks lower than it really was", "Trông thấp hơn thực tế"), ("It looks higher than it really was", "Trông cao hơn thực tế"), ("It does not change", "Không đổi"), ("It becomes blank", "Bị để trống")],
              "Old orders are charged with today's higher cost.", "Đơn cũ bị tính theo mức giá vốn cao hơn của hôm nay."),
            q("An order was placed on 30 December 2025 and shipped on 2 January 2026. Where does it appear?", "Một đơn đặt ngày 30/12/2025 và giao ngày 2/1/2026. Đơn này nằm ở đâu trong báo cáo?",
              [("Revenue in December, Shipped Revenue in January", "Revenue ở tháng 12, Shipped Revenue ở tháng 1"), ("Both in December", "Cả hai ở tháng 12"), ("Both in January", "Cả hai ở tháng 1"), ("Revenue in January, Shipped Revenue in December", "Revenue ở tháng 1, Shipped Revenue ở tháng 12")],
              "Revenue follows the active relationship on `order_date`, Shipped Revenue the one on `ship_date`.", "Revenue đi theo quan hệ active trên `order_date`, Shipped Revenue đi theo quan hệ trên `ship_date`."),
        ]),
    ],
    CT: [
        ("Quick check: rows and filters", "Kiểm tra nhanh: dòng và bộ lọc", [
            q("Three orders: 2 × 100, 1 × 300, 5 × 20. What does `SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )` return?",
              "Có ba đơn: 2 × 100, 1 × 300, 5 × 20. `SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )` trả về bao nhiêu?",
              ["600", ("3,360", "3.360"), "420", "200"], "200 + 300 + 100 = 600. Multiplying the totals, 8 × 420, gives 3,360.", "200 + 300 + 100 = 600. Còn nhân hai tổng, 8 × 420, thì ra 3.360."),
            q("What does DAX do whenever you call a measure inside an iterator?", "DAX làm gì mỗi khi bạn gọi một measure bên trong iterator?",
              [("Wraps it in CALCULATE, so the current row becomes a filter", "Bọc nó trong CALCULATE, nên dòng hiện tại trở thành bộ lọc"), ("Calculates it once and reuses the result", "Tính một lần rồi dùng lại kết quả"),
               ("Removes all filters first", "Gỡ hết bộ lọc trước khi tính"), ("Turns it into a calculated column", "Biến nó thành calculated column")],
              "This is context transition. A plain SUM does not get this treatment.", "Đó là context transition. SUM viết trực tiếp không được xử lý như vậy."),
            q("Which formula returns the revenue of an average month?", "Công thức nào trả về doanh thu của một tháng trung bình?",
              ["`AVERAGEX ( VALUES ( dim_date[month] ), [Revenue] )`", "`AVERAGE ( fact_orders[sales_amount] )`", "`AVERAGEX ( fact_orders, [Revenue] )`", "`AVERAGE ( dim_date[month] )`"],
              "The table has one row per month, so the average is taken over months. Two of the others average over orders.", "Bảng có mỗi tháng một dòng nên phép trung bình tính trên các tháng. Hai công thức khác tính trung bình trên từng đơn."),
            q("`VAR R = [Revenue]` stands outside `AVERAGEX ( VALUES ( dim_date[month] ), R )`. What does the measure return?", "`VAR R = [Revenue]` nằm ngoài `AVERAGEX ( VALUES ( dim_date[month] ), R )`. Measure trả về gì?",
              [("The revenue of the whole period", "Doanh thu của cả kỳ"), ("The revenue of an average month", "Doanh thu của một tháng trung bình"), ("The revenue of the last month", "Doanh thu của tháng cuối"), ("Blank", "Ô trống")],
              "The variable is calculated once. The average of twelve equal numbers is that number.", "Biến chỉ được tính một lần. Trung bình của mười hai số giống nhau vẫn là số đó."),
            q("What does `KEEPFILTERS` change?", "`KEEPFILTERS` thay đổi điều gì?",
              [("The new filter is combined with the existing one", "Bộ lọc mới được kết hợp với bộ lọc đang có"), ("The new filter replaces the existing one", "Bộ lọc mới thay thế bộ lọc đang có"),
               ("All filters on the table are removed", "Mọi bộ lọc trên bảng bị gỡ bỏ"), ("Slicers stop working on the measure", "Slicer không còn tác động lên measure")],
              "Both conditions must hold, so a row outside the list is blank.", "Cả hai điều kiện cùng phải đúng, nên dòng nằm ngoài danh sách để trống."),
        ]),
        ("Case: the bonus report", "Tình huống: báo cáo tiền thưởng", [
            q("Each category earns a bonus of 2% of its revenue above 100 million. The Total row has to be the sum of the rows. Which formula does that?",
              "Mỗi ngành được thưởng 2% phần doanh thu vượt 100 triệu. Dòng Total phải bằng tổng các dòng. Công thức nào làm được?",
              ["`SUMX ( VALUES ( dim_product[category] ), MAX ( [Revenue] - 100000000, 0 ) * 0.02 )`", "`MAX ( [Revenue] - 100000000, 0 ) * 0.02`",
               "`CALCULATE ( MAX ( [Revenue] - 100000000, 0 ) * 0.02, ALL ( dim_product ) )`", "`SUM ( fact_orders[sales_amount] ) * 0.02`"],
              "On the Total row `VALUES` returns five categories, and SUMX adds the five bonuses.", "Ở dòng Total, `VALUES` trả về năm ngành và SUMX cộng năm khoản thưởng."),
            q("Two categories have revenue of 150 and 80 million. The bonus is 2% above 100 million. What does a formula without SUMX show in the Total row?",
              "Hai ngành có doanh thu 150 và 80 triệu. Thưởng 2% phần vượt 100 triệu. Công thức không có SUMX hiện bao nhiêu ở dòng Total?",
              [("2.6 million", "2,6 triệu"), ("1 million", "1 triệu"), ("4.6 million", "4,6 triệu"), ("0", "0")], "(150 + 80 − 100) × 2% = 2.6 million. The right total is 1 million, because only one category passes the threshold.",
              "(150 + 80 − 100) × 2% = 2,6 triệu. Tổng đúng là 1 triệu, vì chỉ một ngành vượt ngưỡng."),
            q("Order A: 1 million before discount, 20% off. Order B: 9 million, no discount. What is the weighted discount?", "Đơn A: 1 triệu trước giảm, giảm 20%. Đơn B: 9 triệu, không giảm. Mức giảm có trọng số là bao nhiêu?",
              ["2%", "10%", "20%", "18%"], "0.2 million off 10 million. The simple average of 20% and 0% would be 10%.", "Giảm 0,2 triệu trên 10 triệu. Trung bình cộng của 20% và 0% là 10%."),
            q("A row shows Beauty. `CALCULATE ( [Revenue], dim_product[category] = \"Fashion\" )` returns…", "Dòng đang xét là Beauty. `CALCULATE ( [Revenue], dim_product[category] = \"Fashion\" )` trả về…",
              [("the revenue of Fashion", "doanh thu của Fashion"), ("blank", "ô trống"), ("the revenue of Beauty", "doanh thu của Beauty"), ("the revenue of both", "doanh thu của cả hai")],
              "The new filter replaces the category of the row. With KEEPFILTERS the cell would be blank.", "Bộ lọc mới thay thế ngành của dòng. Nếu có KEEPFILTERS thì ô này để trống."),
            q("Which total should NOT equal the sum of its rows?", "Dòng tổng nào KHÔNG nên bằng tổng các dòng?",
              [("Distinct customers by category", "Số khách duy nhất theo ngành hàng"), ("Completed revenue by category", "Doanh thu hoàn tất theo ngành hàng"), ("Units sold by category", "Số lượng bán theo ngành hàng"), ("Bonus by category", "Tiền thưởng theo ngành hàng")],
              "A customer who buys from two categories appears in both rows but is one person in the total.", "Khách mua ở hai ngành có mặt ở cả hai dòng, nhưng trong dòng tổng chỉ là một người."),
        ]),
    ],
    CP: [
        ("Quick check: ranks and lists", "Kiểm tra nhanh: xếp hạng và danh sách", [
            q("Products are on the rows. `RANKX ( VALUES ( dim_product[product_name] ), [Revenue] )` shows 1 on every row. Why?",
              "Sản phẩm nằm trên dòng. `RANKX ( VALUES ( dim_product[product_name] ), [Revenue] )` hiện 1 ở mọi dòng. Vì sao?",
              [("The table holds only the product of the row", "Bảng chỉ chứa đúng sản phẩm của dòng đó"), ("RANKX sorts in ascending order by default", "RANKX mặc định xếp tăng dần"),
               ("All products have the same revenue", "Mọi sản phẩm có doanh thu bằng nhau"), ("RANKX needs a calculated column", "RANKX chỉ chạy với calculated column")],
              "Each product competes with itself. `ALL` brings the other products back.", "Sản phẩm nào cũng tự thi với chính mình. `ALL` đưa các sản phẩm khác trở lại."),
            q("Revenue of four products: 90, 70, 70, 50. `RANKX` with its default settings gives the product with 50 which rank?",
              "Doanh thu bốn sản phẩm: 90, 70, 70, 50. Với thiết lập mặc định, `RANKX` xếp sản phẩm 50 hạng mấy?",
              ["4", "3", "2", "1"], "The two products with 70 share rank 2 and rank 3 is skipped. With DENSE the answer would be 3.", "Hai sản phẩm 70 cùng hạng 2 và hạng 3 bị bỏ qua. Nếu dùng DENSE thì đáp án là 3."),
            q("What does `TOPN ( 5, … )` return?", "`TOPN ( 5, … )` trả về gì?",
              [("A table with the first five rows", "Một bảng gồm năm dòng đầu"), ("The sum of the five largest values", "Tổng của năm giá trị lớn nhất"), ("The fifth largest value", "Giá trị lớn thứ năm"), ("A rank from 1 to 5", "Thứ hạng từ 1 đến 5")],
              "That is why it usually goes into CALCULATE as a filter.", "Vì vậy nó thường được đưa vào CALCULATE để làm bộ lọc."),
            q("2024 buyers: An, Bình, Chi. 2025 buyers: Bình, Chi, Dũng, Hà. How many customers were lost?",
              "Khách mua năm 2024: An, Bình, Chi. Khách mua năm 2025: Bình, Chi, Dũng, Hà. Có bao nhiêu khách rời đi?",
              ["1", "2", "3", "0"], "Only An bought in 2024 and not in 2025. Two customers stayed and two were not there in 2024.", "Chỉ có An mua năm 2024 mà không mua năm 2025. Hai khách ở lại, còn hai khách không mua trong năm 2024."),
            q("You want customer groups (Loyal, At risk…) on the axis of a chart. What do you create?", "Bạn muốn đặt nhóm khách (Loyal, At risk…) lên trục của biểu đồ. Bạn tạo gì?",
              [("A calculated column", "Một calculated column"), ("A measure", "Một measure"), ("A bookmark", "Một bookmark"), ("A role in Manage roles", "Một vai trò trong Manage roles")],
              "An axis or slicer needs a column. The price is that it only changes with a refresh.", "Trục và slicer cần một cột. Đổi lại, cột chỉ thay đổi khi refresh."),
        ]),
        ("Case: suppliers and regulars", "Tình huống: nhà cung cấp và khách quen", [
            q("Revenue of five products: 50, 20, 15, 10, 5. Class A goes up to and including 80% of the cumulative revenue. Which products are in class A?",
              "Doanh thu năm sản phẩm: 50, 20, 15, 10, 5. Nhóm A tính đến hết 80% doanh thu cộng dồn. Sản phẩm nào thuộc nhóm A?",
              [("50 and 20", "50 và 20"), "50", ("50, 20 and 15", "50, 20 và 15"), ("50, 20, 15 and 10", "50, 20, 15 và 10")], "Cumulative: 50%, 70%, 85%, 95%, 100%. The third product already passes 80%.", "Cộng dồn: 50%, 70%, 85%, 95%, 100%. Sản phẩm thứ ba đã vượt 80%."),
            q("At UrbanCart 35 of 60 products make 80% of the revenue. A colleague wants to write \"20% of our products make 80% of the revenue\". What do you say?",
              "Ở UrbanCart, 35 trên 60 sản phẩm tạo ra 80% doanh thu. Đồng nghiệp muốn viết \"20% sản phẩm tạo ra 80% doanh thu\". Bạn trả lời thế nào?",
              [("Here it is about 58%, so the sentence is wrong", "Ở đây là khoảng 58%, nên câu đó sai"), ("Fine, the 80/20 rule always holds", "Được, quy luật 80/20 lúc nào cũng đúng"),
               ("Fine if the chart is called Pareto", "Được, miễn là biểu đồ tên Pareto"), ("Remove products until the rule fits", "Bỏ bớt sản phẩm cho đến khi khớp quy luật")],
              "35 / 60 = 58%. The 80/20 rule is a hint, not a law.", "35 / 60 = 58%. 80/20 chỉ là gợi ý, không phải quy luật."),
            q("`CALCULATE ( [Revenue], TOPN ( 5, ALL ( dim_product[product_name] ), [Revenue] ) )` is shown by region. Which five products does the North row use?",
              "`CALCULATE ( [Revenue], TOPN ( 5, ALL ( dim_product[product_name] ), [Revenue] ) )` đặt theo vùng. Dòng North dùng năm sản phẩm nào?",
              [("The five best sellers in the North", "Năm sản phẩm bán tốt nhất ở North"), ("The five best sellers of the whole company", "Năm sản phẩm bán tốt nhất toàn công ty"),
               ("The first five in alphabetical order", "Năm sản phẩm đầu theo bảng chữ cái"), ("The five best sellers of the first region", "Năm sản phẩm bán tốt nhất của vùng đầu tiên")],
              "`ALL` only removes the filter on the product name. The region filter stays while TOPN ranks.", "`ALL` chỉ gỡ bộ lọc trên tên sản phẩm. Bộ lọc vùng vẫn còn khi TOPN xếp hạng."),
            q("A customer bought in January, skipped February and bought again in March. When is this customer \"new\" if you only check the previous month?",
              "Một khách mua tháng 1, nghỉ tháng 2 và mua lại tháng 3. Nếu chỉ xét tháng liền trước, khách này bị tính là \"mới\" vào lúc nào?",
              [("In January and again in March", "Tháng 1, rồi thêm lần nữa ở tháng 3"), ("Only in January", "Chỉ tháng 1"), ("Only in March", "Chỉ tháng 3"), ("Never", "Không tháng nào")],
              "The right check looks at all days before the month, not just one month back.", "Cách kiểm tra đúng là xét mọi ngày trước tháng đó, không chỉ lùi một tháng."),
            q("It is July 2026. Your report counts customers who bought in 2025 but not in 2026 as lost: 233. What is wrong?",
              "Đang là tháng 7/2026. Báo cáo đếm khách mua năm 2025 mà chưa mua năm 2026 là đã rời đi: 233 người. Vấn đề ở đâu?",
              [("Half of 2026 is still to come, so many may yet return", "Năm 2026 còn nửa năm nữa, nhiều khách vẫn có thể quay lại"), ("EXCEPT cannot compare two years", "EXCEPT không so được hai năm"),
               ("Lost customers must be counted by product", "Khách rời đi phải đếm theo sản phẩm"), ("The number should be negative", "Con số này phải là số âm")],
              "Compare periods of the same length, for example the last 12 months with the 12 months before.", "Hãy so các kỳ dài bằng nhau, chẳng hạn 12 tháng gần nhất với 12 tháng trước đó."),
        ]),
    ],
    TI: [
        ("Quick check: periods", "Kiểm tra nhanh: các khoảng thời gian", [
            q("The fiscal year runs from 1 April to 31 March. What is the second argument of `DATESYTD`?", "Năm tài chính chạy từ 1/4 đến 31/3. Đối số thứ hai của `DATESYTD` là gì?",
              ["`\"03-31\"`", "`\"04-01\"`", "`\"12-31\"`", "`4`"], "The argument is the last day of the fiscal year, month first.", "Đối số là ngày cuối của năm tài chính, viết tháng trước, ngày sau."),
            q("`DATESINPERIOD ( dim_date[date], MAX ( dim_date[date] ), -1, MONTH )` on the row February 2026 (last day: the 28th) starts on which day?",
              "Ở dòng tháng 2/2026 (ngày cuối là 28), `DATESINPERIOD ( dim_date[date], MAX ( dim_date[date] ), -1, MONTH )` bắt đầu từ ngày nào?",
              [("29 January", "29/1"), ("1 February", "1/2"), ("28 January", "28/1"), ("1 January", "1/1")],
              "One month before 28 February is 28 January, and the range starts the day after. For whole months, count back from the first day.", "Lùi một tháng từ 28/2 là 28/1, và khoảng ngày bắt đầu từ hôm sau. Muốn lấy tháng trọn vẹn thì hãy lùi từ ngày đầu tháng."),
            q("Monthly revenue: 60, 90, 120. What does the three-month average show in the third month?", "Doanh thu ba tháng: 60, 90, 120. Trung bình ba tháng ở tháng thứ ba là bao nhiêu?",
              ["90", "270", "105", "120"], "(60 + 90 + 120) / 3 = 90. 270 is the sum of the window.", "(60 + 90 + 120) / 3 = 90. Còn 270 là tổng của cả ba tháng."),
            q("Which figure must NOT be added up over the months of a quarter?", "Số liệu nào KHÔNG được cộng dồn qua các tháng trong quý?",
              [("Units in stock at month end", "Số lượng tồn kho cuối tháng"), ("Number of orders", "Số đơn hàng"), ("Units sold", "Số lượng bán"), ("Shipping cost", "Chi phí vận chuyển")],
              "Stock is a balance. The same goods are counted again every month.", "Tồn kho là số dư. Cùng một lô hàng được đếm lại mỗi tháng."),
            q("A manager compares daily sales with last year. Why use −364 days instead of the same date?", "Quản lý so doanh thu từng ngày với năm ngoái. Vì sao nên lùi 364 ngày thay vì lấy cùng ngày?",
              [("364 is exactly 52 weeks, so Sunday meets Sunday", "364 ngày đúng bằng 52 tuần, nên Chủ nhật so với Chủ nhật"), ("Power BI years have 364 days", "Năm trong Power BI có 364 ngày"),
               ("It corrects for leap years", "Để bù cho năm nhuận"), ("It makes Tết fall on the same day", "Để Tết rơi vào cùng một ngày")],
              "The weekday matters a lot in retail. Tết still needs its own mapping table.", "Trong bán lẻ, thứ trong tuần ảnh hưởng rất nhiều. Riêng Tết vẫn cần một bảng đối chiếu."),
        ]),
        ("Case: the July meeting", "Tình huống: cuộc họp tháng 7", [
            q("Revenue January–June 2026: 600. January–June 2025: 500. Full year 2025: 1,200. How is 2026 doing so far?",
              "Doanh thu tháng 1–6/2026: 600. Tháng 1–6/2025: 500. Cả năm 2025: 1.200. Năm 2026 đến nay thế nào?",
              [("Up 20%", "Tăng 20%"), ("Down 50%", "Giảm 50%"), ("Up 100%", "Tăng 100%"), ("Down 20%", "Giảm 20%")], "Compare six months with six months: 600 / 500 − 1 = +20%. Against the full year it would look like −50%.", "So sáu tháng với sáu tháng: 600 / 500 − 1 = +20%. So với cả năm thì trông như giảm 50%."),
            q("The monthly growth column shows −100% from July to December 2026. What is the cause?", "Cột tăng trưởng theo tháng hiện −100% từ tháng 7 đến tháng 12/2026. Nguyên nhân là gì?",
              [("These months have no revenue yet, and blank counts as 0", "Các tháng này chưa có doanh thu, và ô trống được tính như 0"), ("The Date table ends in June", "Bảng Date kết thúc ở tháng 6"),
               ("Last year's revenue is missing", "Thiếu doanh thu năm ngoái"), ("SAMEPERIODLASTYEAR only works on years", "SAMEPERIODLASTYEAR chỉ dùng được cho cả năm")],
              "Test the current period with ISBLANK before calculating growth.", "Hãy kiểm tra kỳ hiện tại bằng ISBLANK trước khi tính tăng trưởng."),
            q("In `VAR LastDay = MAX ( dim_date[date] ) RETURN CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] <= LastDay )`, what would happen without `ALL ( dim_date )` if the Date table is NOT marked as a date table and months are on the rows?",
              "Trong `VAR LastDay = MAX ( dim_date[date] ) RETURN CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] <= LastDay )`, nếu bỏ `ALL ( dim_date )` khi bảng Date CHƯA được đánh dấu là date table và tháng nằm trên dòng, chuyện gì xảy ra?",
              [("Each row shows only its own month", "Mỗi dòng chỉ hiện doanh thu của tháng đó"), ("Every row shows the grand total", "Dòng nào cũng hiện tổng chung"), ("The formula returns an error", "Công thức báo lỗi"), ("The total restarts every quarter", "Số cộng dồn tính lại mỗi quý")],
              "The month filter of the row stays, so earlier months cannot be seen.", "Bộ lọc tháng của dòng vẫn còn nên không thấy được các tháng trước."),
            q("Stock was counted on 30 January (Friday): 5,115 units. The January row uses `LASTDATE ( dim_date[date] )`. What does it show?",
              "Kho đếm hàng vào thứ Sáu 30/1: 5.115 sản phẩm. Dòng tháng 1 dùng `LASTDATE ( dim_date[date] )`. Ô này hiện gì?",
              [("Blank, because there is no count on 31 January", "Để trống, vì ngày 31/1 không có số đếm"), ("5,115", "5.115"), ("0 with a warning", "0 kèm cảnh báo"), ("The count of December", "Số đếm của tháng 12")],
              "LASTDATE takes the last calendar day. LASTNONBLANK finds the last day with a value.", "LASTDATE lấy ngày cuối trên lịch. LASTNONBLANK tìm ngày cuối cùng có giá trị."),
            q("The bank wants a number that is not disturbed by Tết or the year-end sale and can be compared in any month. Which one do you offer?",
              "Ngân hàng cần một con số không bị Tết hay đợt giảm giá cuối năm làm lệch, và tháng nào cũng so được. Bạn đưa số nào?",
              [("Revenue of the last 12 months", "Doanh thu 12 tháng gần nhất"), ("Year to date", "Lũy kế từ đầu năm"), ("Revenue of the current month", "Doanh thu của tháng hiện tại"), ("Growth against last month", "Tăng trưởng so với tháng trước")],
              "A 12-month window always contains each season exactly once.", "Cửa sổ 12 tháng luôn chứa mỗi mùa đúng một lần."),
        ]),
    ],
    IR: [
        ("Quick check: the right tool", "Kiểm tra nhanh: chọn đúng công cụ", [
            q("Three pages show the same chart with revenue, orders and average order value. How do you turn them into one page without DAX?",
              "Ba trang có cùng một biểu đồ, lần lượt là doanh thu, số đơn và giá trị đơn trung bình. Làm sao gộp thành một trang mà không cần viết DAX?",
              [("Field parameter", "Field parameter"), ("Drillthrough page", "Trang drillthrough"), ("Numeric range parameter", "Numeric range parameter"), ("Tooltip page", "Trang tooltip")],
              "Modeling > New parameter > Fields creates the list of measures and a slicer.", "Modeling > New parameter > Fields tạo danh sách measure và một slicer."),
            q("A manager wants to right-click a region and land on a page with only the orders of that region. What do you set up?",
              "Quản lý muốn bấm phải vào một vùng rồi tới trang chỉ có đơn của vùng đó. Bạn thiết lập gì?",
              ["Drillthrough", "Bookmark", "Calculation group", "What-if parameter"], "Drag `region` into the Drill through box of the target page.", "Kéo `region` vào ô Drill through của trang đích."),
            q("Readers click \"Show as table\" and their slicer choices disappear. What is the likely cause?", "Người xem bấm nút \"Xem dạng bảng\" thì các lựa chọn trên slicer biến mất. Nguyên nhân thường là gì?",
              [("The bookmark was saved with Data turned on", "Bookmark được lưu khi mục Data đang bật"), ("The table has no slicer", "Bảng không có slicer"), ("The page uses drillthrough", "Trang có dùng drillthrough"), ("The measure uses ALLSELECTED", "Measure có dùng ALLSELECTED")],
              "With Data on, a bookmark also restores the filters of the moment it was saved.", "Khi bật Data, bookmark khôi phục luôn bộ lọc tại lúc nó được lưu."),
            q("What does `SELECTEDVALUE ( dim_customer[region], \"All regions\" )` return when two regions are selected?", "Khi chọn hai vùng, `SELECTEDVALUE ( dim_customer[region], \"All regions\" )` trả về gì?",
              ["All regions", ("The first region", "Vùng đầu tiên"), ("Both names, separated by a comma", "Cả hai tên, cách nhau bằng dấu phẩy"), ("An error", "Báo lỗi")],
              "Anything other than exactly one value gives the second argument.", "Hễ không phải đúng một giá trị thì hàm trả về đối số thứ hai."),
            q("In a calculation group, what does `SELECTEDMEASURE ()` stand for?", "Trong calculation group, `SELECTEDMEASURE ()` đại diện cho gì?",
              [("Whichever measure the visual is using", "Measure mà visual đang dùng"), ("The first measure in the model", "Measure đầu tiên trong model"), ("The measure picked in a field parameter only", "Chỉ measure được chọn trong field parameter"), ("The measure you clicked last in the Data pane", "Measure bạn bấm gần nhất trong Data pane")],
              "One item such as YTD then works for every measure.", "Nhờ vậy, một mục như YTD dùng được cho mọi measure."),
        ]),
        ("Case: a report for managers", "Tình huống: báo cáo cho quản lý", [
            q("Categories A, B and C have revenue of 20, 30 and 50. The slicer keeps A and B. What does A show with `ALLSELECTED`, and with `ALL`?",
              "Ngành A, B, C có doanh thu 20, 30, 50. Slicer chỉ giữ A và B. Tỷ trọng của A là bao nhiêu khi dùng `ALLSELECTED`, và khi dùng `ALL`?",
              [("40% and 20%", "40% và 20%"), ("20% and 40%", "20% và 40%"), ("40% and 40%", "40% và 40%"), ("100% and 20%", "100% và 20%")],
              "ALLSELECTED: 20 / 50. ALL: 20 / 100.", "ALLSELECTED: 20 / 50. ALL: 20 / 100."),
            q("Revenue is 200 million. The scenario raises prices by 10% and loses 5% of the units. What is the result?", "Doanh thu là 200 triệu. Kịch bản tăng giá 10% và mất 5% số lượng bán. Kết quả là bao nhiêu?",
              [("209 million", "209 triệu"), ("220 million", "220 triệu"), ("210 million", "210 triệu"), ("190 million", "190 triệu")], "200 × 1.10 × 0.95 = 209. Adding the percentages (+5%) would give 210.", "200 × 1,10 × 0,95 = 209. Nếu cộng hai tỷ lệ (+5%) thì ra 210."),
            q("A table column is built with `FORMAT ( [Achievement %], \"0.0%\" )`. Sorting puts 9.0% after 10.0%. How do you fix it?",
              "Một cột trong bảng dùng `FORMAT ( [Achievement %], \"0.0%\" )`. Khi sắp xếp, 9.0% đứng sau 10.0%. Sửa thế nào?",
              [("Show the number itself and set the percent format on the measure", "Hiện thẳng con số và đặt định dạng phần trăm cho measure"), ("Add two decimals to the FORMAT text", "Thêm hai chữ số thập phân vào chuỗi FORMAT"),
               ("Sort in descending order", "Đổi sang sắp xếp giảm dần"), ("Wrap it in ALLSELECTED", "Bọc thêm ALLSELECTED")],
              "FORMAT returns text, and text sorts character by character.", "FORMAT trả về chữ, mà chữ thì được sắp xếp theo từng ký tự."),
            q("The region Unknown has no target, and `SWITCH ( TRUE (), [Achievement %] >= 1, \"On target\", \"Behind\" )` calls it Behind. What do you change?",
              "Vùng Unknown không có chỉ tiêu, và `SWITCH ( TRUE (), [Achievement %] >= 1, \"On target\", \"Behind\" )` ghi là Behind. Bạn sửa gì?",
              [("Test ISBLANK ( [Target] ) first and return \"No target\"", "Xét ISBLANK ( [Target] ) trước và trả về \"No target\""), ("Delete the customers without a region", "Xóa các khách chưa có vùng"),
               ("Set the target of Unknown to 1", "Đặt chỉ tiêu của Unknown bằng 1"), ("Change >= to >", "Đổi >= thành >")],
              "A blank achievement fails the first test and falls through to the last answer.", "Tỷ lệ để trống không thỏa điều kiện đầu nên rơi xuống đáp án cuối."),
            q("You have 12 measures and want year-to-date, last-year and growth versions of each. What saves the most work?", "Bạn có 12 measure và muốn mỗi measure có thêm bản lũy kế, bản năm trước và bản tăng trưởng. Cách nào đỡ công nhất?",
              [("One calculation group with three items", "Một calculation group có ba mục"), ("36 new measures", "36 measure mới"), ("Three field parameters", "Ba field parameter"), ("Three pages with bookmarks", "Ba trang gắn bookmark")],
              "Three formulas with SELECTEDMEASURE () cover all 12 measures.", "Ba công thức dùng SELECTEDMEASURE () là đủ cho cả 12 measure."),
        ]),
    ],
    PS: [
        ("Quick check: speed", "Kiểm tra nhanh: tốc độ", [
            q("In Performance Analyzer a visual shows DAX query 180 ms, Visual display 150 ms, Other 6,200 ms. What do you try first?",
              "Trong Performance Analyzer, một visual có DAX query 180 ms, Visual display 150 ms, Other 6.200 ms. Bạn thử điều gì trước?",
              [("Fewer visuals on the page", "Giảm số visual trên trang"), ("Rewrite the measure with variables", "Viết lại measure bằng biến"), ("Turn the measure into a column", "Chuyển measure thành cột"), ("Change the colours of the chart", "Đổi màu biểu đồ")],
              "\"Other\" is mostly time spent waiting for the other visuals.", "\"Other\" phần lớn là thời gian chờ các visual khác."),
            q("A table has 5 million rows. Which column usually takes the most space?", "Một bảng có 5 triệu dòng. Cột nào thường chiếm nhiều chỗ nhất?",
              [("order_id, different on every row", "order_id, mỗi dòng một giá trị"), ("status, 3 different values", "status, 3 giá trị khác nhau"), ("order_date without a time", "order_date không có giờ"), ("channel_id, 4 different values", "channel_id, 4 giá trị khác nhau")],
              "Columns with many different values hardly compress.", "Cột có quá nhiều giá trị khác nhau gần như không nén được."),
            q("Why split `2026-06-30 14:25:07` into a date and a time column?", "Vì sao nên tách `2026-06-30 14:25:07` thành cột ngày và cột giờ?",
              [("Two columns with few different values compress better than one with millions", "Hai cột có ít giá trị khác nhau nén tốt hơn một cột có hàng triệu giá trị"), ("DAX cannot read a time", "DAX không đọc được giờ"),
               ("The table gets fewer rows", "Bảng sẽ có ít dòng hơn"), ("Relationships need text columns", "Relationship cần cột dạng text")],
              "A year has 365 dates and 86,400 seconds per day, but 31.5 million different seconds.", "Một năm có 365 ngày, một ngày có 86.400 giây, nhưng cả năm có tới 31,5 triệu giây khác nhau."),
            q("A measure uses `[Revenue]` three times. What is the simplest improvement?", "Một measure gọi `[Revenue]` ba lần. Cách cải thiện đơn giản nhất là gì?",
              [("Store it in a VAR and use the variable", "Lưu vào VAR rồi dùng biến đó"), ("Copy the SUM into all three places", "Chép thẳng SUM vào cả ba chỗ"), ("Wrap each call in FILTER", "Bọc mỗi lần gọi bằng FILTER"), ("Add ALL to each call", "Thêm ALL vào mỗi lần gọi")],
              "The variable is calculated once, and the formula is easier to read.", "Biến chỉ được tính một lần, và công thức cũng dễ đọc hơn."),
            q("The customer average should react to the year slicer. Where does the calculation belong?", "Mức trung bình của khách phải thay đổi theo slicer năm. Phép tính này nên nằm ở đâu?",
              [("In a measure", "Trong một measure"), ("In a calculated column on dim_customer", "Trong calculated column trên dim_customer"), ("In a Power Query step", "Trong một bước Power Query"), ("In a calculated column on fact_orders", "Trong calculated column trên fact_orders")],
              "Columns are fixed at refresh. Only measures follow the reader's choices.", "Cột được tính cố định lúc refresh. Chỉ measure mới thay đổi theo lựa chọn của người xem."),
        ]),
        ("Case: before publishing", "Tình huống: trước khi publish", [
            q("The North manager must not see figures of other regions. A colleague sets the region slicer to North and hides it. Is that enough?",
              "Quản lý vùng North không được xem số của vùng khác. Đồng nghiệp đặt slicer ở North rồi ẩn đi. Như vậy đủ chưa?",
              [("No, the data is still in the model. Use row-level security", "Chưa, dữ liệu vẫn nằm trong model. Phải dùng row-level security"), ("Yes, hidden slicers cannot be changed", "Đủ, slicer đã ẩn thì không ai đổi được"),
               ("Yes, if the page is also hidden", "Đủ, nếu ẩn luôn cả trang"), ("No, the slicer has to be on every page", "Chưa, phải đặt slicer trên mọi trang")],
              "Slicers and hidden pages are presentation. RLS removes the rows before they reach the reader.", "Slicer và trang ẩn chỉ là cách trình bày. RLS loại các dòng trước khi chúng tới người xem."),
            q("RLS works in View as, but after publishing one manager still sees everything. What is the most likely reason?", "RLS chạy đúng khi dùng View as, nhưng sau khi publish, một quản lý vẫn thấy hết. Lý do dễ gặp nhất là gì?",
              [("They are a Member or Contributor of the workspace", "Người đó là Member hoặc Contributor của workspace"), ("RLS needs a refresh every hour", "RLS phải refresh mỗi giờ"),
               ("USERPRINCIPALNAME only works in Desktop", "USERPRINCIPALNAME chỉ chạy trong Desktop"), ("The report has too many pages", "Báo cáo có quá nhiều trang")],
              "RLS only restricts Viewers.", "RLS chỉ giới hạn người có vai trò Viewer."),
            q("30 regions, and managers change often. Which setup is easiest to maintain?", "Có 30 vùng, và quản lý thay đổi thường xuyên. Cách nào dễ duy trì nhất?",
              [("One role that reads a table of e-mails and regions", "Một vai trò đọc bảng ghi e-mail và vùng"), ("30 roles, one per region", "30 vai trò, mỗi vùng một vai trò"), ("30 copies of the report", "30 bản sao của báo cáo"), ("One page per region", "Mỗi vùng một trang")],
              "A change of manager is then one row in the table.", "Khi đổi quản lý, chỉ cần sửa một dòng trong bảng."),
            q("One person belongs to the roles North and South. What do they see?", "Một người nằm trong cả hai vai trò North và South. Họ thấy gì?",
              [("North and South", "Cả North và South"), ("Nothing", "Không thấy gì"), ("Only North", "Chỉ North"), ("The whole company", "Toàn công ty")], "Roles add up: a row is visible if any of the roles allows it.", "Các vai trò được gộp lại: chỉ cần một vai trò cho phép là thấy được dòng đó."),
            q("Customers may return goods within 30 days, which changes the status of the old order. Incremental refresh reloads the last 10 days. What goes wrong?",
              "Khách được trả hàng trong 30 ngày, khi đó trạng thái đơn cũ sẽ thay đổi. Incremental refresh chỉ nạp lại 10 ngày gần nhất. Lỗi gì xảy ra?",
              [("Late returns stay Completed, and revenue is too high", "Đơn trả muộn vẫn là Completed, doanh thu cao hơn thực tế"), ("Orders are loaded twice", "Đơn bị nạp hai lần"),
               ("New orders are missing", "Thiếu các đơn mới"), ("Nothing, old rows are always checked", "Không sao, dòng cũ lúc nào cũng được kiểm tra")],
              "Rows older than 10 days are never read again. Reload at least 30 days here.", "Những dòng cũ hơn 10 ngày không được đọc lại nữa. Ở đây cần nạp lại ít nhất 30 ngày."),
        ]),
    ],
    CAP: [
        ("Quick check: numbers that agree", "Kiểm tra nhanh: những con số phải khớp nhau", [
            q("Revenue is 619.3 million, but 6.1 million of it belong to a region without a target. The target is 614 million. Which achievement do you report?",
              "Doanh thu là 619,3 triệu, trong đó 6,1 triệu thuộc một vùng không có chỉ tiêu. Chỉ tiêu là 614 triệu. Bạn báo cáo tỷ lệ đạt bao nhiêu?",
              [("99.9%, with a note about the 6.1 million", "99,9%, kèm ghi chú về 6,1 triệu"), ("100.9%, all revenue counts", "100,9%, doanh thu nào cũng được tính"), ("100%, rounded", "100%, đã làm tròn"), ("No figure until every customer has a region", "Không ghi gì cho đến khi khách nào cũng có vùng")],
              "Both sides of the ratio must cover the same regions: 613.2 / 614 = 99.9%. The note explains where the rest is.", "Hai vế của tỷ lệ phải cùng phạm vi: 613,2 / 614 = 99,9%. Ghi chú cho biết phần còn lại nằm ở đâu."),
            q("Lost = −40, Gained = +25, Kept = −5 (million). Revenue last year was 200 million. What is this year's revenue?",
              "Lost = −40, Gained = +25, Kept = −5 (triệu). Doanh thu năm trước là 200 triệu. Doanh thu năm nay là bao nhiêu?",
              [("180 million", "180 triệu"), ("220 million", "220 triệu"), ("185 million", "185 triệu"), ("130 million", "130 triệu")],
              "200 − 40 + 25 − 5 = 180. The three parts always add up to the change.", "200 − 40 + 25 − 5 = 180. Ba phần cộng lại luôn bằng phần chênh lệch."),
            q("The slicer shows 2026. Which table must you iterate to find customers who bought in 2025 but not in 2026?", "Slicer đang chọn năm 2026. Muốn tìm khách có mua năm 2025 nhưng không mua năm 2026, bạn phải đi qua bảng nào?",
              ["VALUES ( dim_customer[customer_id] )", "VALUES ( fact_orders[customer_id] )", "VALUES ( dim_date[date] )", "VALUES ( fact_orders[order_id] )"],
              "Under the 2026 filter, fact_orders only contains customers with an order in 2026.", "Khi lọc năm 2026, fact_orders chỉ còn những khách có đơn trong năm 2026."),
            q("At the end of June 900 units are in stock. In the last 12 months 540 units were sold. How many months will the stock last?", "Cuối tháng 6 kho còn 900 sản phẩm. 12 tháng qua bán được 540 sản phẩm. Hàng còn đủ bán bao nhiêu tháng?",
              [("20 months", "20 tháng"), ("1.7 months", "1,7 tháng"), ("45 months", "45 tháng"), ("12 months", "12 tháng")],
              "540 / 12 = 45 units per month, and 900 / 45 = 20 months.", "540 / 12 = 45 sản phẩm mỗi tháng, và 900 / 45 = 20 tháng."),
            q("Region A is 10 million ahead of its target, region B 12 million behind. The table is titled \"Gap still to close\". What should the Total show?",
              "Vùng A vượt chỉ tiêu 10 triệu, vùng B thiếu 12 triệu. Bảng có tiêu đề \"Phần còn phải bù\". Dòng Total nên hiện bao nhiêu?",
              [("12 million", "12 triệu"), ("2 million", "2 triệu"), ("22 million", "22 triệu"), ("0", "0")],
              "The surplus of A does not help B. SUMX over the regions adds only the gaps.", "Phần dư của A không giúp được B. SUMX đi qua từng vùng và chỉ cộng phần thiếu."),
        ]),
        ("Case: in front of the board", "Tình huống: trước ban giám đốc", [
            q("Customers who stayed spend a little more than last year, yet revenue fell because many others left. Which proposal fits?", "Khách ở lại chi nhiều hơn năm trước một chút, nhưng doanh thu vẫn giảm vì nhiều người khác đã rời đi. Đề xuất nào phù hợp?",
              [("Contact the customers who left, starting with a small test", "Liên hệ những khách đã rời đi, thử trước với một nhóm nhỏ"), ("Give every customer 10% off", "Giảm giá 10% cho mọi khách hàng"),
               ("Raise the prices for the customers who stayed", "Tăng giá đối với những khách còn ở lại"), ("Buy more stock of the best sellers", "Nhập thêm những mặt hàng bán chạy nhất")],
              "The action has to address the cause, and the cause is the customers who left.", "Việc cần làm phải nhắm đúng nguyên nhân, mà nguyên nhân là khách rời đi."),
            q("Which sentence is a recommendation, not just an observation?", "Câu nào là khuyến nghị, không chỉ là quan sát?",
              [("Call Central's former customers in July and measure how many return", "Trong tháng 7, gọi lại khách cũ ở miền Trung và đo số người quay lại"), ("Central reached 91.0% of its target", "Miền Trung đạt 91,0% chỉ tiêu"),
               ("Central has the lowest achievement of the three regions with a target", "Miền Trung có tỷ lệ đạt thấp nhất trong ba vùng có chỉ tiêu"), ("Revenue in Central fell by 20.7%", "Doanh thu miền Trung giảm 20,7%")],
              "It says who does what, when, and how to tell whether it worked.", "Câu này cho biết làm gì, khi nào và dựa vào đâu để biết có hiệu quả."),
            q("Your plan assumes that 10% of the lost revenue can be won back. Where does this number belong?", "Kế hoạch của bạn giả định sẽ kéo lại được 10% doanh thu đã mất. Con số này nên đặt ở đâu?",
              [("On the page, marked as an assumption", "Ngay trên trang, ghi rõ là giả định"), ("Only in the DAX code", "Chỉ nằm trong code DAX"), ("In an e-mail after the meeting", "Trong e-mail gửi sau cuộc họp"), ("Nowhere, it would raise questions", "Không ghi, vì sẽ bị hỏi thêm")],
              "Readers can then discuss the assumption itself instead of doubting the whole report.", "Khi đó người đọc bàn đúng vào giả định, thay vì nghi ngờ cả báo cáo."),
            q("The meeting is cut from 20 minutes to 5. What do you show first?", "Cuộc họp bị rút từ 20 phút còn 5 phút. Bạn trình bày gì trước?",
              [("The recommendation and the one number behind it", "Khuyến nghị và con số quan trọng nhất đứng sau nó"), ("How the data was cleaned", "Cách bạn làm sạch dữ liệu"), ("Every chart, but faster", "Mọi biểu đồ, nhưng nói nhanh hơn"), ("The data model", "Mô hình dữ liệu")],
              "If time runs out after two minutes, the board has still heard what matters.", "Nếu hết giờ sau hai phút, ban giám đốc vẫn đã nghe điều quan trọng nhất."),
            q("An hour before the meeting, Accounting reports 3 million more revenue than your page. What do you do first?", "Một giờ trước cuộc họp, phòng kế toán báo doanh thu cao hơn trang của bạn 3 triệu. Bạn làm gì trước?",
              [("Compare the definitions: period, order status, refunds", "So lại định nghĩa: khoảng thời gian, trạng thái đơn, hoàn tiền"), ("Change your number to match theirs", "Sửa số của mình cho khớp với họ"), ("Remove the revenue from the page", "Bỏ doanh thu khỏi trang"), ("Say nothing unless somebody asks", "Không nói gì, trừ khi có người hỏi")],
              "Most differences come from definitions. Once you know the reason, one line on the page explains it.", "Phần lớn chênh lệch đến từ định nghĩa. Khi biết lý do, chỉ cần một dòng ghi chú trên trang."),
        ]),
    ],
}


def main() -> None:
    n_q = 0
    for topic, pair in QUIZZES.items():
        folder = ROOT / "problems" / topic / "quizzes"
        folder.mkdir(parents=True, exist_ok=True)
        for n, (title, title_vi, questions) in enumerate(pair, 1):
            slug = f"{topic}-quiz-{n}"
            assert len(questions) == 5, slug
            doc = {"slug": slug, "title": title, "title_vi": title_vi, "questions": questions}
            text = "# generated by scripts/authoring/gen_pbii_quizzes.py\n" + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=120)
            (folder / f"{slug}.yaml").write_text(text, encoding="utf-8", newline="\n")
            n_q += len(questions)
    print(n_q, "questions")


if __name__ == "__main__":
    main()
