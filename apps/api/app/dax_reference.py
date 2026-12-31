# apps/api/app/dax_reference.py
"""DAX formula summary of Intermediate Power BI (owner request 2026-12-28), by course topic, Premium only.

Pure data. Every formula without `desktop=True` runs in the grader's DAX engine: packages/grader/tests/test_dax_reference.py
evaluates it on the UrbanCart model. `rows` / `filters` say in which visual it is evaluated there."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Formula:
    name: str
    name_vi: str
    use: str  # when to use it
    use_vi: str
    code: str
    note: str = ""  # the usual mistake
    note_vi: str = ""
    desktop: bool = False  # only works in Power BI Desktop, not in the exercises on the site
    rows: tuple[str, ...] = ()
    filters: dict[str, list[Any]] = field(default_factory=dict)


@dataclass(frozen=True)
class Section:
    slug: str  # topic slug; the page links to the lesson once the topic is published
    title: str
    title_vi: str
    formulas: tuple[Formula, ...]


Y25 = {"dim_date[year]": [2025]}
Y26 = {"dim_date[year]": [2026]}
CAT, MONTH, REGION = ("dim_product[category]",), ("dim_date[month]",), ("dim_customer[region]",)

SECTIONS: tuple[Section, ...] = (
    Section("pbii-data-modeling", "Advanced Data Modeling", "Data modeling nâng cao", (
        Formula("Actual against target", "Thực tế so với chỉ tiêu",
                "Orders and targets are two fact tables that share the Date table.", "Đơn hàng và chỉ tiêu là hai bảng fact cùng nối với bảng Date.",
                "Target = SUM ( fact_target[target_amount] )\n\nAchievement % = DIVIDE ( [Revenue], [Target] )",
                "Do not go below the level of the target. A monthly target on a daily axis falls on one day.", "Đừng xem chi tiết hơn mức của chỉ tiêu. Chỉ tiêu tháng đặt lên trục ngày sẽ dồn vào một ngày.", rows=MONTH, filters=Y26),
        Formula("Filter a table without a relationship", "Lọc bảng không có quan hệ",
                "Pass the region of the row to a table that is not connected to it.", "Truyền vùng của dòng đang xét sang một bảng không nối với nó.",
                "Target by Region =\nCALCULATE (\n    SUM ( fact_target[target_amount] ),\n    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )\n)",
                "The first argument is the source, the second the column that receives the filter.", "Đối số đầu là nguồn, đối số sau là cột nhận bộ lọc.", rows=REGION, filters=Y25),
        Formula("Use a second date column", "Dùng cột ngày thứ hai",
                "Count by ship date while the model is connected by order date.", "Tính theo ngày giao trong khi model đang nối theo ngày đặt.",
                "Shipped Revenue =\nCALCULATE (\n    [Revenue],\n    USERELATIONSHIP ( fact_orders[ship_date], dim_date[date] )\n)",
                "The inactive relationship must already exist in the model.", "Quan hệ inactive phải được tạo sẵn trong model.", rows=MONTH, filters=Y25),
        Formula("Many-to-many through a bridge", "Nhiều-nhiều qua bảng bridge",
                "Revenue by tag when a customer can carry several tags.", "Doanh thu theo nhãn khi một khách có thể mang nhiều nhãn.",
                "Tagged Revenue = CALCULATE ( [Revenue], bridge_customer_tag )",
                "The rows do not add up to the total, because one customer can appear in several of them.", "Các dòng cộng lại không ra dòng tổng vì một khách có thể nằm ở nhiều dòng.", rows=("dim_tag[tag_name]",)),
        Formula("Two-way filter in one measure", "Lọc hai chiều trong một measure",
                "The same result as above, without changing the relationship for the whole model.", "Cho cùng kết quả như trên mà không phải đổi quan hệ của cả model.",
                "Tagged Revenue =\nCALCULATE (\n    [Revenue],\n    CROSSFILTER ( bridge_customer_tag[customer_id], dim_customer[customer_id], BOTH )\n)", rows=("dim_tag[tag_name]",)),
        Formula("Cost valid on the order date", "Giá vốn có hiệu lực vào ngày đặt",
                "Calculated column on fact_orders. The history table has one row per price period.", "Calculated column trên fact_orders. Bảng lịch sử có mỗi giai đoạn giá một dòng.",
                "fact_orders[cost_at_order] =\nVAR ThisProduct = fact_orders[product_id]\nVAR ThisDate = fact_orders[order_date]\nRETURN\n    fact_orders[quantity]\n        * MAXX (\n            FILTER (\n                cost_history,\n                cost_history[product_id] = ThisProduct\n                    && cost_history[valid_from] <= ThisDate\n                    && cost_history[valid_to] >= ThisDate\n            ),\n            cost_history[unit_cost]\n        )",
                "If two periods overlap, MAXX silently takes the higher price. Check the history table first.", "Nếu hai giai đoạn chồng nhau, MAXX sẽ lặng lẽ lấy giá cao hơn. Hãy kiểm tra bảng lịch sử trước.", rows=CAT),
        Formula("Count rows on the many side", "Đếm dòng ở phía nhiều",
                "Calculated column on dim_customer: number of orders of each customer.", "Calculated column trên dim_customer: số đơn của từng khách.",
                "dim_customer[order_count] = COUNTROWS ( RELATEDTABLE ( fact_orders ) )",
                "Customers without orders are blank. Add + 0 if the report should show 0.", "Khách chưa có đơn sẽ để trống. Cộng thêm 0 nếu báo cáo cần hiện số 0.", rows=REGION),
    )),
    Section("pbii-context-transition", "Iterators & Context Transition", "Iterator và context transition", (
        Formula("Calculate per row, then add", "Tính từng dòng rồi cộng", "The value has to be calculated for each order before it is summed.", "Giá trị phải được tính cho từng đơn trước khi cộng.",
                "Gross Sales =\nSUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )",
                "SUM ( quantity ) * SUM ( unit_price ) multiplies two totals and means nothing.", "SUM ( quantity ) * SUM ( unit_price ) nhân hai con số tổng với nhau nên không có ý nghĩa.", rows=CAT, filters=Y25),
        Formula("Average per month", "Trung bình theo tháng", "Average over months, customers or stores instead of over orders.", "Lấy trung bình theo tháng, theo khách hoặc theo cửa hàng thay vì theo đơn.",
                "Avg Monthly Revenue = AVERAGEX ( VALUES ( dim_date[month_start] ), [Revenue] )",
                "Months without revenue are left out of the average. Use [Revenue] + 0 to count them as 0.", "Tháng không có doanh thu bị bỏ khỏi phép trung bình. Dùng [Revenue] + 0 nếu muốn tính là 0.", rows=CAT, filters=Y25),
        Formula("Best period", "Kỳ cao nhất", "The highest monthly value in the current selection.", "Giá trị tháng cao nhất trong phạm vi đang chọn.",
                "Best Month Revenue = MAXX ( VALUES ( dim_date[month_start] ), [Revenue] )", rows=CAT, filters=Y25),
        Formula("Weighted average", "Trung bình có trọng số", "Percentages of orders with very different values.", "Tính trung bình tỷ lệ phần trăm của các đơn có giá trị rất khác nhau.",
                "Weighted Discount % =\nVAR Gross =\n    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] )\nVAR Discount =\n    SUMX ( fact_orders, fact_orders[quantity] * fact_orders[unit_price] * fact_orders[discount_pct] / 100 )\nRETURN\n    DIVIDE ( Discount, Gross )", rows=CAT, filters=Y25),
        Formula("A Total that equals its rows", "Dòng Total bằng tổng các dòng", "Formulas with a threshold, MAX or IF give a different result in the Total row.", "Công thức có ngưỡng, MAX hoặc IF cho kết quả khác ở dòng Total.",
                "Bonus =\nSUMX (\n    VALUES ( dim_product[category] ),\n    MAX ( [Revenue] - 100000000, 0 ) * 0.02\n)",
                "The column inside VALUES must be the one on the rows of the visual.", "Cột trong VALUES phải là cột đang nằm trên hàng của visual.", rows=CAT, filters=Y25),
        Formula("Add a filter, keep the old one", "Thêm bộ lọc, giữ bộ lọc cũ", "Show a value only for selected categories and leave the others blank.", "Chỉ hiện giá trị của các ngành được chọn, các ngành khác để trống.",
                "Focus Revenue =\nCALCULATE (\n    [Revenue],\n    KEEPFILTERS ( dim_product[category] IN { \"Electronics\", \"Fashion\" } )\n)",
                "Without KEEPFILTERS every row shows the same number.", "Không có KEEPFILTERS thì mọi dòng hiện cùng một số.", rows=CAT, filters=Y25),
        Formula("A different result in the Total row", "Kết quả riêng cho dòng Total", "Hide or replace a total that would mislead readers.", "Ẩn hoặc thay dòng tổng có thể gây hiểu nhầm.",
                "Revenue Share % =\nIF (\n    ISINSCOPE ( dim_product[category] ),\n    DIVIDE ( [Revenue], CALCULATE ( [Revenue], ALL ( dim_product ) ) )\n)", rows=CAT, filters=Y25),
        Formula("Compare with the average", "So sánh với mức trung bình", "Count the customers who spend more than average.", "Đếm số khách chi nhiều hơn mức trung bình.",
                "Customers above Avg =\nVAR AvgPerCustomer =\n    AVERAGEX ( VALUES ( fact_orders[customer_id] ), [Revenue] )\nRETURN\n    COUNTROWS (\n        FILTER ( VALUES ( fact_orders[customer_id] ), [Revenue] > AvgPerCustomer )\n    )",
                "Keep the average in a variable outside FILTER. Inside, it would be calculated for each customer alone.", "Đặt mức trung bình vào biến bên ngoài FILTER. Nếu để bên trong, nó bị tính riêng cho từng khách.", rows=REGION, filters=Y25),
    )),
    Section("pbii-customer-product", "Customer and Product Analysis", "Phân tích khách hàng và sản phẩm", (
        Formula("Rank", "Xếp hạng", "Position of each product by revenue.", "Thứ hạng của từng sản phẩm theo doanh thu.",
                "Product Rank =\nIF (\n    ISINSCOPE ( dim_product[product_name] ),\n    RANKX ( ALL ( dim_product[product_name] ), [Revenue],, DESC, DENSE )\n)",
                "Use ALLSELECTED instead of ALL if the rank should follow the slicers on products.", "Dùng ALLSELECTED thay cho ALL nếu muốn thứ hạng theo slicer sản phẩm.", rows=("dim_product[product_name]",), filters=Y25),
        Formula("Revenue of the top N", "Doanh thu của top N", "How much do the five best products bring in?", "Năm sản phẩm bán tốt nhất mang về bao nhiêu?",
                "Top 5 Revenue =\nCALCULATE (\n    [Revenue],\n    TOPN ( 5, ALL ( dim_product[product_name] ), [Revenue], DESC )\n)",
                "TOPN returns more than N rows when there is a tie in the last place.", "TOPN trả về nhiều hơn N dòng khi có đồng hạng ở vị trí cuối.", filters=Y25),
        Formula("Cumulative share (Pareto)", "Tỷ trọng cộng dồn (Pareto)", "Which products make up the first 80% of revenue?", "Những sản phẩm nào tạo ra 80% doanh thu đầu tiên?",
                "Cumulative % =\nVAR ThisRevenue = [Revenue]\nVAR Products =\n    ADDCOLUMNS ( ALL ( dim_product[product_name] ), \"@Revenue\", [Revenue] )\nRETURN\n    DIVIDE (\n        SUMX ( FILTER ( Products, [@Revenue] >= ThisRevenue ), [@Revenue] ),\n        SUMX ( Products, [@Revenue] )\n    )", rows=("dim_product[product_name]",), filters=Y25),
        Formula("New customers", "Khách hàng mới", "Customers whose first completed order falls in the current period.", "Khách có đơn hoàn tất đầu tiên nằm trong kỳ đang xét.",
                "New Customers =\nVAR PeriodStart = MIN ( dim_date[date] )\nRETURN\n    COUNTROWS (\n        FILTER (\n            VALUES ( fact_orders[customer_id] ),\n            NOT ISBLANK ( [Revenue] )\n                && ISBLANK (\n                    CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] < PeriodStart )\n                )\n        )\n    )",
                "In the first months of the data nearly everyone looks new. Leave these months out of the analysis.", "Ở những tháng đầu của dữ liệu, gần như ai cũng là khách mới. Hãy bỏ các tháng này khỏi phân tích.", rows=MONTH, filters=Y25),
        Formula("Customers who came back", "Khách quay lại từ năm trước", "Bought this year and also last year.", "Có mua trong năm nay và cả năm trước.",
                "Returning Customers =\nCOUNTROWS (\n    INTERSECT (\n        VALUES ( fact_orders[customer_id] ),\n        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), SAMEPERIODLASTYEAR ( dim_date[date] ) )\n    )\n)",
                "This version counts orders of every status.", "Công thức này tính cả đơn ở mọi trạng thái.", rows=REGION, filters=Y25),
        Formula("Lost customers", "Khách đã rời đi", "Bought last year, not this year.", "Có mua năm trước nhưng không mua năm nay.",
                "Lost Customers =\nCOUNTROWS (\n    EXCEPT (\n        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), SAMEPERIODLASTYEAR ( dim_date[date] ) ),\n        VALUES ( fact_orders[customer_id] )\n    )\n)",
                "Only compare full periods. Halfway through a year many customers simply have not bought yet.", "Chỉ so sánh các kỳ đã trọn vẹn. Giữa năm, nhiều khách chỉ đơn giản là chưa mua.", rows=REGION, filters=Y25),
        Formula("Name of the best seller", "Tên sản phẩm bán chạy nhất", "Show the leading product as text in a card.", "Hiện tên sản phẩm dẫn đầu trên một card.",
                "Best Seller =\nCONCATENATEX (\n    TOPN ( 1, VALUES ( dim_product[product_name] ), [Revenue], DESC ),\n    dim_product[product_name],\n    \", \"\n)", rows=CAT, filters=Y25),
        Formula("Customers by spending level", "Số khách theo mức chi", "Count the customers above a fixed amount.", "Đếm số khách chi vượt một mức cố định.",
                "Big Spenders =\nCOUNTROWS (\n    FILTER (\n        ADDCOLUMNS ( VALUES ( fact_orders[customer_id] ), \"@Spent\", [Revenue] ),\n        [@Spent] >= 5000000\n    )\n)", rows=REGION, filters=Y25),
    )),
    Section("pbii-time-intelligence", "Advanced Time Intelligence", "Time intelligence nâng cao", (
        Formula("Year to date", "Lũy kế từ đầu năm", "Running total that restarts every January.", "Cộng dồn từ đầu năm, sang tháng 1 thì tính lại.",
                "Revenue YTD = TOTALYTD ( [Revenue], dim_date[date] )", "The Date table must be marked and contain every day of the year.", "Bảng Date phải được đánh dấu và có đủ mọi ngày trong năm.", rows=MONTH, filters=Y25),
        Formula("Fiscal year to date", "Lũy kế theo năm tài chính", "The fiscal year ends on 30 June.", "Năm tài chính kết thúc ngày 30/6.",
                "Revenue FYTD = CALCULATE ( [Revenue], DATESYTD ( dim_date[date], \"06-30\" ) )",
                "The text is the last day of the fiscal year, in the order month-day.", "Đoạn text là ngày cuối của năm tài chính, viết theo thứ tự tháng-ngày.", rows=MONTH, filters=Y25),
        Formula("Growth against last year", "Tăng trưởng so với cùng kỳ", "Compare each period with the same period of last year.", "So mỗi kỳ với cùng kỳ năm trước.",
                "Revenue YoY % =\nVAR Now = [Revenue]\nVAR LastYear = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )\nRETURN\n    IF ( NOT ISBLANK ( Now ), DIVIDE ( Now - LastYear, LastYear ) )",
                "Without the IF, months that have not happened yet show −100%.", "Không có IF thì những tháng chưa tới sẽ hiện −100%.", rows=MONTH, filters=Y26),
        Formula("Growth against last month", "Tăng trưởng so với tháng trước", "Month over month, also across the turn of the year.", "So với tháng liền trước, kể cả khi bước sang năm mới.",
                "Revenue MoM % =\nVAR Now = [Revenue]\nVAR LastMonth = CALCULATE ( [Revenue], DATEADD ( dim_date[date], -1, MONTH ) )\nRETURN\n    IF ( NOT ISBLANK ( Now ), DIVIDE ( Now - LastMonth, LastMonth ) )", rows=MONTH, filters=Y26),
        Formula("Three-month average", "Trung bình 3 tháng", "Smooth a jagged monthly line.", "Làm mượt đường doanh thu lên xuống theo tháng.",
                "Revenue 3M Avg =\nVAR Period =\n    DATESBETWEEN ( dim_date[date], EDATE ( MIN ( dim_date[date] ), -2 ), MAX ( dim_date[date] ) )\nRETURN\n    CALCULATE ( AVERAGEX ( VALUES ( dim_date[month_start] ), [Revenue] ), Period )",
                "Count back from the first day of the month. DATESINPERIOD counts from the last day and adds days of a fourth month in February, April, June and November.", "Hãy lùi từ ngày đầu tháng. DATESINPERIOD lùi từ ngày cuối nên tháng 2, 4, 6 và 11 bị dính thêm ngày của tháng thứ tư.", rows=MONTH, filters=Y25),
        Formula("Running total over all years", "Cộng dồn qua mọi năm", "Accumulate since the first day of the data.", "Cộng dồn từ ngày đầu tiên của dữ liệu.",
                "Revenue to Date =\nVAR LastDay = MAX ( dim_date[date] )\nRETURN\n    CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] <= LastDay )", rows=MONTH, filters=Y25),
        Formula("Compare an unfinished year fairly", "So sánh công bằng khi năm chưa hết", "Data stops in June 2026: compare it with January to June 2025 only.", "Dữ liệu dừng ở tháng 6/2026: chỉ so với tháng 1 đến tháng 6/2025.",
                "Revenue LY to Date =\nVAR LastOrder = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )\nRETURN\n    CALCULATE (\n        [Revenue],\n        SAMEPERIODLASTYEAR (\n            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )\n        )\n    )",
                "Comparing half of 2026 with the whole of 2025 looks like a collapse.", "So nửa năm 2026 với cả năm 2025 sẽ trông như doanh thu sụp đổ.", filters=Y26),
        Formula("Stock at the end of the period", "Tồn kho cuối kỳ", "Balances are not added over time. Take the last day that has data.", "Số dư không cộng theo thời gian. Hãy lấy ngày cuối cùng có dữ liệu.",
                "Closing Stock =\nCALCULATE (\n    SUM ( fact_stock[stock_units] ),\n    LASTNONBLANK ( dim_date[date], CALCULATE ( SUM ( fact_stock[stock_units] ) ) )\n)",
                "SUM over a quarter would count the same goods three times.", "SUM cả quý sẽ đếm cùng một lô hàng ba lần.", rows=MONTH, filters=Y26),
    )),
    Section("pbii-interactive-reports", "Interactive Reports", "Báo cáo tương tác", (
        Formula("Dynamic title", "Tiêu đề động", "The title follows the slicer. Use it in Format > Title > fx.", "Tiêu đề thay đổi theo slicer. Dùng ở Format > Title > fx.",
                "Report Title =\n\"Revenue \" & SELECTEDVALUE ( dim_product[category], \"of all categories\" )", "The second argument is shown when several values are selected.", "Đối số thứ hai được hiện khi người xem chọn nhiều giá trị.", rows=CAT, filters=Y25),
        Formula("Share of the selection", "Tỷ trọng trong phần đang chọn", "The visible rows add up to 100%, whatever the slicer says.", "Các dòng đang hiện luôn cộng lại bằng 100%, dù slicer chọn gì.",
                "Share of Selection % =\nDIVIDE ( [Revenue], CALCULATE ( [Revenue], ALLSELECTED ( dim_product[category] ) ) )", "With ALL the share always refers to all categories, also the hidden ones.", "Dùng ALL thì tỷ trọng luôn tính trên mọi ngành, kể cả ngành đang bị ẩn.", rows=CAT, filters=Y25),
        Formula("Colour by result", "Màu theo kết quả", "Conditional formatting: choose Field value and pick this measure.", "Conditional formatting: chọn Field value rồi chọn measure này.",
                "Target Color =\nSWITCH (\n    TRUE (),\n    [Achievement %] >= 1, \"#2E9D63\",\n    [Achievement %] >= 0.9, \"#D99A1E\",\n    \"#C8483A\"\n)", "Do not rely on colour alone. Show the percentage next to it.", "Đừng chỉ dựa vào màu. Hãy hiện kèm con số phần trăm.", rows=MONTH, filters=Y26),
        Formula("What-if parameter", "Tham số what-if", "Let readers try a price change with a slider. Modeling > New parameter creates this table.", "Cho người xem thử thay đổi giá bằng thanh trượt. Modeling > New parameter tạo sẵn bảng này.",
                "Price Change = GENERATESERIES ( -0.2, 0.2, 0.01 )\n\nPrice Change Value = SELECTEDVALUE ( 'Price Change'[Price Change], 0 )\n\nRevenue Scenario = [Revenue] * ( 1 + [Price Change Value] )",
                "The scenario assumes that quantities stay the same.", "Kịch bản này giả định số lượng bán không đổi.", desktop=True),
        Formula("Switch between measures", "Đổi measure bằng slicer", "One chart, several metrics. 'Metric' is a small table that is not connected to the model.", "Một biểu đồ, nhiều chỉ số. 'Metric' là bảng nhỏ không nối với model.",
                "Selected Metric =\nSWITCH (\n    SELECTEDVALUE ( Metric[Name], \"Revenue\" ),\n    \"Revenue\", [Revenue],\n    \"Orders\", [Total Orders]\n)",
                "Field parameters do the same without DAX, and keep the number format of each measure.", "Field parameter làm được việc này mà không cần viết DAX, và giữ đúng định dạng số của từng measure.", desktop=True),
    )),
    Section("pbii-performance-security", "Performance and Security", "Hiệu năng và bảo mật", (
        Formula("Calculate once, use twice", "Tính một lần, dùng nhiều lần", "Store a measure in a variable when the formula needs it more than once.", "Lưu measure vào biến khi công thức cần dùng nó nhiều lần.",
                "Margin % =\nVAR Sales = [Revenue]\nVAR Cost =\n    CALCULATE ( SUM ( fact_orders[cost_amount] ), fact_orders[status] = \"Completed\" )\nRETURN\n    DIVIDE ( Sales - Cost, Sales )", rows=CAT, filters=Y25),
        Formula("Filter columns, not tables", "Lọc cột, không lọc cả bảng", "Faster than FILTER ( fact_orders, … ), which goes through the whole table.", "Nhanh hơn FILTER ( fact_orders, … ), vì cách kia đi qua cả bảng.",
                "Big Orders =\nCALCULATE (\n    COUNTROWS ( fact_orders ),\n    fact_orders[quantity] >= 3,\n    fact_orders[status] = \"Completed\"\n)",
                "A plain condition replaces an existing filter on the same column. Add KEEPFILTERS if it should be kept.", "Điều kiện viết thẳng sẽ thay bộ lọc có sẵn trên cùng cột. Thêm KEEPFILTERS nếu muốn giữ lại.", rows=CAT, filters=Y25),
        Formula("Fixed row-level security", "RLS cố định", "Rule on dim_customer in Modeling > Manage roles.", "Quy tắc trên dim_customer trong Modeling > Manage roles.",
                "[region] = \"North\"", "Test every role with View as before you publish.", "Kiểm tra từng vai trò bằng View as trước khi publish.", desktop=True),
        Formula("Dynamic row-level security", "RLS động", "Rule on a table that lists which e-mail may see which region.", "Quy tắc trên bảng ghi e-mail nào được xem vùng nào.",
                "[email] = USERPRINCIPALNAME ()", "RLS does not restrict people with the Admin, Member or Contributor role in the workspace.", "RLS không giới hạn người có vai trò Admin, Member hoặc Contributor trong workspace.", desktop=True),
    )),
    Section("pbii-capstone", "Capstone: Report to the Board", "Dự án cuối khóa: báo cáo ban giám đốc", (
        Formula("Total only over rows with a target", "Tổng chỉ tính những dòng có chỉ tiêu", "Both sides of a ratio must cover the same regions, in the Total row too.", "Hai vế của tỷ lệ phải cùng phạm vi, kể cả ở dòng Total.",
                "Region Target =\nCALCULATE (\n    SUM ( fact_target[target_amount] ),\n    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )\n)\n\nRevenue with Target =\nSUMX (\n    VALUES ( dim_customer[region] ),\n    IF ( NOT ISBLANK ( [Region Target] ), [Revenue] )\n)",
                "Dividing [Revenue] by the target counts customers without a region and makes the result look better.", "Lấy [Revenue] chia chỉ tiêu sẽ tính cả khách chưa có vùng, và kết quả trông đẹp hơn thực tế.", rows=REGION, filters=Y25),
        Formula("Revenue of customers who left", "Doanh thu của khách đã rời đi", "How much did customers without a purchase this year spend last year?", "Những khách năm nay không mua đã chi bao nhiêu trong năm trước?",
                "Lost Revenue =\nSUMX (\n    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue] ) ),\n    CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )\n)",
                "Start from dim_customer. VALUES ( fact_orders[customer_id] ) only knows customers with an order this year.", "Hãy đi từ dim_customer. VALUES ( fact_orders[customer_id] ) chỉ biết những khách có đơn trong năm nay.", rows=REGION, filters=Y25),
        Formula("Average units sold per month", "Số lượng bán trung bình mỗi tháng", "Pace of sales over the last 12 months. Divide the closing stock by it to get the months of cover.", "Tốc độ bán của 12 tháng gần nhất. Lấy tồn kho cuối kỳ chia cho số này để ra số tháng bán hết.",
                "Avg Monthly Units =\nVAR LastOrder = CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )\nRETURN\n    CALCULATE (\n        SUM ( fact_orders[quantity] ),\n        fact_orders[status] = \"Completed\",\n        DATESINPERIOD ( dim_date[date], LastOrder, -12, MONTH )\n    ) / 12",
                "Count back from the last order, not from MAX ( dim_date[date] ): the Date table runs to the end of the year.", "Hãy lùi từ ngày có đơn cuối cùng, đừng lùi từ MAX ( dim_date[date] ), vì bảng Date kéo dài đến hết năm.", rows=CAT, filters=Y26),
        Formula("Add up only the gaps", "Chỉ cộng phần còn thiếu", "The Total should not let one month's surplus hide another month's gap.", "Dòng Total không nên để tháng dư che mất tháng thiếu.",
                "Gap to Target =\nSUMX (\n    VALUES ( dim_date[month_start] ),\n    MAX ( [Target] - [Revenue], 0 )\n)",
                "Without SUMX the Total nets surplus against gap.", "Không có SUMX thì dòng Total lấy phần dư trừ vào phần thiếu.", rows=MONTH, filters=Y25),
    )),
)

FORMULA_COUNT = sum(len(s.formulas) for s in SECTIONS)
