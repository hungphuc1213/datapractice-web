# scripts/authoring/gen_pbi_intermediate2.py
"""Topics 4-7 of Intermediate Power BI (customers and products, time intelligence, interactive reports, performance and
security). Written by gen_pbi_intermediate.py, which owns the formats; this file only holds the problems."""

from __future__ import annotations

from typing import Any

from gen_pbi_fundamentals import dax, wrong_dax
from gen_pbi_intermediate import P2, REV_EN, REV_VI, REVENUE, STAR, TARGET_REL

COMPLETED = 'fact_orders[status] = "Completed"'
ORDERS = f"Orders = CALCULATE ( COUNTROWS ( fact_orders ), {COMPLETED} )"
STOCK_REL = "fact_stock.count_date -> dim_date.date"
Y = lambda v: {"dim_date[year]": [v]}  # noqa: E731


def problems() -> list[P2]:  # noqa: PLR0915
    P: list[P2] = []

    def D(num, slug, topic, title, title_vi, diff, tags, ctx, ctx_vi, req, req_vi, sol, walk, walk_vi, rows, values, filters=None, wrong=(), extra=(), **kw):  # type: ignore[no-untyped-def]
        flt: dict[str, list[Any]] = filters or {}
        P.append(P2(num, slug, topic, title, title_vi, diff, tags, "dax", [*STAR, *extra], ctx, ctx_vi, req, req_vi, sol, walk, walk_vi,
                    wrong=list(wrong), rows=rows, values=values, filters=flt, **kw))

    # ============================================================================ topic 4: customers and products
    T = "pbii-customer-product"
    name = "dim_product[product_name]"
    D(218, "rank-the-products", T, "Rank the Products", "Xếp hạng sản phẩm", "easy", ["rankx", "all"],
      "The buying team meets the suppliers next week and wants a ranking of all 60 products by 2025 revenue. In the first draft every product "
      "was number 1.",
      "Tuần sau đội mua hàng gặp nhà cung cấp và cần bảng xếp hạng 60 sản phẩm theo doanh thu năm 2025. Ở bản nháp đầu tiên, sản phẩm nào cũng "
      "đứng hạng 1.",
      [REV_EN, "`Product Rank`: position of the product among **all** products, 1 for the highest `Revenue`."],
      [REV_VI, "`Product Rank`: thứ hạng của sản phẩm trong **toàn bộ** sản phẩm, `Revenue` cao nhất là hạng 1."],
      dax(REVENUE, f"Product Rank = RANKX ( ALL ( {name} ), [Revenue] )"),
      f"`RANKX` calculates `[Revenue]` for every row of the table in its first argument and looks up where the current product stands. "
      f"`VALUES ( {name} )` contains only the product of the row, so each product competes with itself. `ALL` brings the other 59 back. The "
      "default order is descending, so the highest value gets rank 1.",
      f"`RANKX` tính `[Revenue]` cho từng dòng của bảng ở đối số thứ nhất, rồi xem sản phẩm hiện tại đứng ở đâu. `VALUES ( {name} )` chỉ chứa đúng "
      "sản phẩm của dòng đang xét, nên sản phẩm nào cũng tự thi với chính mình. `ALL` đưa 59 sản phẩm còn lại trở về. Thứ tự mặc định là giảm "
      "dần nên giá trị cao nhất có hạng 1.",
      [name], ["Revenue", "Product Rank"], Y(2025),
      [wrong_dax("VALUES holds one product: everything ranks 1", "VALUES chỉ có một sản phẩm: dòng nào cũng hạng 1", dax(REVENUE, f"Product Rank = RANKX ( VALUES ( {name} ), [Revenue] )")),
       wrong_dax("ascending order: the weakest product is number 1", "Xếp tăng dần: sản phẩm bán kém nhất lại đứng hạng 1",
                 dax(REVENUE, f"Product Rank = RANKX ( ALL ( {name} ), [Revenue],, ASC )"))])
    share5 = "Top 5 Share % = DIVIDE ( [Top 5 Revenue], [Revenue] )"
    D(219, "top-five-share", T, "How Much Do the Top Five Bring In?", "Năm sản phẩm đầu bảng mang về bao nhiêu?", "medium", ["topn", "calculate"],
      "If a region lives on five products, one empty shelf hurts. Management wants to see, for each region, how much of the revenue comes from "
      "**that region's own** five best products.",
      "Nếu cả một vùng chỉ sống nhờ năm sản phẩm thì hết hàng một món là thấy ngay. Ban quản lý muốn biết ở mỗi vùng, năm sản phẩm bán tốt nhất "
      "**của chính vùng đó** chiếm bao nhiêu doanh thu.",
      [REV_EN, "`Top 5 Revenue`: `Revenue` of the five products with the highest `Revenue` in the region of the row.", "`Top 5 Share %`: `Top 5 Revenue` divided by `Revenue`."],
      [REV_VI, "`Top 5 Revenue`: `Revenue` của năm sản phẩm có `Revenue` cao nhất trong vùng của dòng.", "`Top 5 Share %`: `Top 5 Revenue` chia `Revenue`."],
      dax(REVENUE, f"Top 5 Revenue =\nCALCULATE (\n    [Revenue],\n    TOPN ( 5, ALL ( {name} ), [Revenue], DESC )\n)", share5),
      "`TOPN` returns a table with five product names, and `CALCULATE` uses that table as a filter. The ranking is done inside the current "
      "filter context, so each region gets its own five. To fix the company-wide top five for every region, you would have to remove the region "
      "filter while ranking.",
      "`TOPN` trả về một bảng gồm năm tên sản phẩm, và `CALCULATE` dùng bảng đó làm bộ lọc. Việc xếp hạng diễn ra trong filter context hiện tại, nên "
      "mỗi vùng có năm sản phẩm riêng. Nếu muốn mọi vùng dùng chung top 5 của cả công ty, bạn phải gỡ bộ lọc vùng trong lúc xếp hạng.",
      ["dim_customer[region]"], ["Revenue", "Top 5 Revenue", "Top 5 Share %"], Y(2025),
      [wrong_dax("the five weakest products", "Lấy nhầm năm sản phẩm bán kém nhất", dax(REVENUE, f"Top 5 Revenue = CALCULATE ( [Revenue], TOPN ( 5, ALL ( {name} ), [Revenue], ASC ) )", share5)),
       wrong_dax("the top five of the whole company for every region", "Vùng nào cũng dùng top 5 của cả công ty",
                 dax(REVENUE, f"Top 5 Revenue =\nCALCULATE (\n    [Revenue],\n    TOPN ( 5, ALL ( {name} ), CALCULATE ( [Revenue], ALL ( dim_customer ) ), DESC )\n)", share5))])
    cum = (f"Cumulative % =\nVAR ThisRevenue = [Revenue]\nVAR Products =\n    ADDCOLUMNS ( ALL ( {name} ), \"@Revenue\", [Revenue] )\nRETURN\n    DIVIDE (\n"
           "        SUMX ( FILTER ( Products, [@Revenue] >= ThisRevenue ), [@Revenue] ),\n        SUMX ( Products, [@Revenue] )\n    )")
    abc = 'Class =\nSWITCH (\n    TRUE (),\n    [Cumulative %] <= 0.8, "A",\n    [Cumulative %] <= 0.95, "B",\n    "C"\n)'
    D(220, "abc-classes", T, "ABC Classes for the Warehouse", "Phân nhóm ABC cho kho hàng", "hard", ["pareto", "addcolumns", "switch"],
      "The warehouse can count some products every week and the rest once a quarter. It uses the ABC method: sort the products by revenue, add "
      "them up from the top, and split at 80% and 95%.",
      "Kho chỉ đủ người để kiểm đếm một số sản phẩm mỗi tuần, phần còn lại mỗi quý một lần. Họ dùng cách phân nhóm ABC: xếp sản phẩm theo doanh thu, "
      "cộng dồn từ trên xuống, rồi cắt ở mốc 80% và 95%.",
      [REV_EN, "`Cumulative %`: `Revenue` of this product and of every product that sells more, divided by the `Revenue` of all products.",
       "`Class`: `A` up to and including 0.80, `B` up to and including 0.95, `C` above."],
      [REV_VI, "`Cumulative %`: `Revenue` của sản phẩm này và mọi sản phẩm bán nhiều hơn nó, chia `Revenue` của toàn bộ sản phẩm.",
       "`Class`: `A` đến hết 0,80, `B` đến hết 0,95, trên mức đó là `C`."],
      dax(REVENUE, cum, abc),
      "`ADDCOLUMNS` builds a small table in memory: 60 products with their revenue. `ThisRevenue` holds the value of the current row, and `FILTER` "
      "keeps the products that sell at least as much. Without `ALL`, that table would contain one product and every row would show 100%. In "
      "`SWITCH ( TRUE (), … )` the first true condition wins, so the limits go from low to high.",
      "`ADDCOLUMNS` dựng một bảng nhỏ trong bộ nhớ: 60 sản phẩm kèm doanh thu. `ThisRevenue` giữ giá trị của dòng hiện tại, còn `FILTER` giữ lại các "
      "sản phẩm bán bằng hoặc nhiều hơn. Thiếu `ALL` thì bảng đó chỉ có một sản phẩm và dòng nào cũng ra 100%. Trong `SWITCH ( TRUE (), … )`, điều "
      "kiện đúng đầu tiên được chọn, nên hãy viết các mốc từ thấp đến cao.",
      [name], ["Revenue", "Cumulative %", "Class"], Y(2025),
      [wrong_dax("without ALL every product is 100% of itself, class C", "Thiếu ALL: sản phẩm nào cũng là 100% của chính nó và rơi vào nhóm C", dax(REVENUE, cum.replace("ALL (", "VALUES ("), abc)),
       wrong_dax("adds up from the bottom: the weakest products become class A", "Cộng dồn từ dưới lên: sản phẩm bán kém nhất thành nhóm A", dax(REVENUE, cum.replace(">= ThisRevenue", "<= ThisRevenue"), abc))])
    buyers = f"Buyers = CALCULATE ( DISTINCTCOUNT ( fact_orders[customer_id] ), {COMPLETED} )"
    new = ("New Customers =\nVAR MonthStart = MIN ( dim_date[date] )\nRETURN\n    COUNTROWS (\n        FILTER (\n            VALUES ( fact_orders[customer_id] ),\n"
           "            NOT ISBLANK ( [Revenue] )\n                && ISBLANK (\n                    CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] < MonthStart )\n"
           "                )\n        )\n    )")
    D(221, "new-customers-by-month", T, "New Customers Each Month", "Khách mới theo tháng", "hard", ["filter", "isblank", "customer-analysis"],
      "Marketing pays for ads to win **new** customers. The number of buyers per month does not tell them whether the ads work, because regular "
      "customers are in it too.",
      "Đội marketing chi tiền quảng cáo để có khách **mới**. Số người mua mỗi tháng không cho biết quảng cáo có hiệu quả không, vì trong đó có cả "
      "khách quen.",
      [REV_EN, "`Buyers`: number of different customers with a Completed order in the month.",
       "`New Customers`: buyers of the month who have **no Completed order before** the month, in any earlier year either."],
      [REV_VI, "`Buyers`: số khách khác nhau có đơn Completed trong tháng.",
       "`New Customers`: những khách mua trong tháng và **chưa có đơn Completed nào trước** tháng đó, kể cả ở các năm trước."],
      dax(REVENUE, buyers, new),
      "`FILTER` checks the customers of the month one by one. For each one, the second condition calculates the revenue of all days before the month. "
      "`ALL ( dim_date )` removes the month of the row, so the past becomes visible. (On a marked date table, a filter on `date` does this by itself, but "
      "writing it out keeps the formula readable and safe.) Looking only at the previous month is not enough: a regular customer who skipped one month "
      "would count as new.",
      "`FILTER` kiểm tra từng khách mua trong tháng. Với mỗi khách, điều kiện thứ hai tính doanh thu của mọi ngày trước tháng đó. `ALL ( dim_date )` "
      "gỡ bộ lọc tháng của dòng để nhìn lại được quá khứ. (Với bảng Date đã đánh dấu, điều kiện trên cột `date` tự làm việc này, nhưng viết rõ ra thì công "
      "thức dễ đọc và an toàn hơn.) Chỉ nhìn tháng liền trước là chưa đủ: khách quen nghỉ mua một tháng sẽ bị tính thành khách mới.",
      ["dim_date[month]"], ["Buyers", "New Customers"], Y(2025),
      [wrong_dax("only the previous month is checked: regulars who skipped a month look new", "Chỉ xét tháng liền trước: khách quen nghỉ một tháng bị tính là khách mới",
                 dax(REVENUE, buyers, new.replace("VAR MonthStart = MIN ( dim_date[date] )\nRETURN\n    ", "").replace("ALL ( dim_date ), dim_date[date] < MonthStart", "PREVIOUSMONTH ( dim_date[date] )")))], blank_is_zero=True)
    who = lambda t: f"CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), {COMPLETED}{t} )"  # noqa: E731
    ly = ", SAMEPERIODLASTYEAR ( dim_date[date] )"
    two = lambda f, a, b: f"COUNTROWS (\n    {f} (\n        {a},\n        {b}\n    )\n)"  # noqa: E731
    D(222, "kept-and-lost-customers", T, "Kept and Lost Customers", "Khách ở lại và khách rời đi", "medium", ["intersect", "except", "calculatetable"],
      "Revenue in 2025 grew a little, so nobody asked about customers. The regional managers now want to know how many buyers of 2024 came back in "
      "2025, and how many did not.",
      "Doanh thu năm 2025 tăng nhẹ nên không ai hỏi gì về khách hàng. Giờ các quản lý vùng muốn biết trong số khách mua năm 2024, bao nhiêu người "
      "quay lại trong năm 2025 và bao nhiêu người không.",
      ["Only **Completed** orders count.", "`Kept Customers`: customers who bought in 2025 **and** in 2024.", "`Lost Customers`: customers who bought in 2024 but **not** in 2025."],
      ["Chỉ tính đơn **Completed**.", "`Kept Customers`: khách có mua trong năm 2025 **và** cả năm 2024.", "`Lost Customers`: khách có mua năm 2024 nhưng **không** mua năm 2025."],
      dax("Kept Customers =\n" + two("INTERSECT", who(""), who(ly)), "Lost Customers =\n" + two("EXCEPT", who(ly), who(""))),
      "Each `CALCULATETABLE` returns a list of customers: the buyers of this year and the buyers of last year. `INTERSECT` keeps those on both lists, "
      "`EXCEPT` those only on the first. The order matters for `EXCEPT`: swapped, it returns the customers who are **new** compared with last year.",
      "Mỗi `CALCULATETABLE` trả về một danh sách khách: người mua năm nay và người mua năm trước. `INTERSECT` giữ những ai có trong cả hai danh sách, "
      "`EXCEPT` giữ những ai chỉ có trong danh sách thứ nhất. Với `EXCEPT` thì thứ tự rất quan trọng: đảo lại, bạn nhận được những khách **mới** so với "
      "năm trước.",
      ["dim_customer[region]"], ["Kept Customers", "Lost Customers"], Y(2025),
      [wrong_dax("EXCEPT the wrong way round: new customers, not lost ones", "Đảo thứ tự trong EXCEPT: ra khách mới chứ không phải khách rời đi",
                 dax("Kept Customers =\n" + two("INTERSECT", who(""), who(ly)), "Lost Customers =\n" + two("EXCEPT", who(""), who(ly)))),
       wrong_dax("cancelled and returned orders count as purchases", "Tính cả đơn hủy và đơn trả là có mua",
                 dax("Kept Customers =\nCOUNTROWS (\n    INTERSECT (\n        VALUES ( fact_orders[customer_id] ),\n        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), SAMEPERIODLASTYEAR ( dim_date[date] ) )\n    )\n)",
                     "Lost Customers =\nCOUNTROWS (\n    EXCEPT (\n        CALCULATETABLE ( VALUES ( fact_orders[customer_id] ), SAMEPERIODLASTYEAR ( dim_date[date] ) ),\n        VALUES ( fact_orders[customer_id] )\n    )\n)"))],
      blank_is_zero=True)
    c_orders = f"dim_customer[order_count] =\nCALCULATE ( COUNTROWS ( fact_orders ), {COMPLETED} )"
    c_last = f"dim_customer[last_order] =\nCALCULATE ( MAX ( fact_orders[order_date] ), {COMPLETED} )"
    group = ('dim_customer[customer_group] =\nVAR DaysSince =\n    DATEDIFF ( dim_customer[last_order], DATE ( 2026, 6, 30 ), DAY )\nRETURN\n    SWITCH (\n        TRUE (),\n'
             '        ISBLANK ( dim_customer[order_count] ), "No order",\n        dim_customer[order_count] >= 5 && DaysSince <= 120, "Loyal",\n        dim_customer[order_count] >= 5, "At risk",\n        "Occasional"\n    )')
    cust = "Customers = COUNTROWS ( dim_customer )"
    D(223, "customer-groups", T, "Whom Should We Call First?", "Nên gọi cho nhóm khách nào trước?", "hard", ["calculated-column", "switch", "rfm"],
      "The call centre can phone about 150 customers this month. The best list is not the biggest spenders but the good customers who have gone "
      "quiet. Group the customers by how **often** and how **recently** they bought, as of 30 June 2026.",
      "Tháng này tổng đài gọi được khoảng 150 khách. Danh sách đáng gọi nhất không phải người chi nhiều nhất mà là khách tốt đã lâu không quay lại. "
      "Hãy chia nhóm khách theo **số lần mua** và **lần mua gần nhất**, tính đến ngày 30/6/2026.",
      ["Create the calculated column `dim_customer[customer_group]`. Only **Completed** orders count.",
       "`No order`: never bought. `Loyal`: at least 5 orders, the last one at most 120 days before 30 June 2026. `At risk`: at least 5 orders, the last one longer ago. "
       "`Occasional`: everyone else.",
       "`Customers`: number of customers.", REV_EN],
      ["Tạo calculated column `dim_customer[customer_group]`. Chỉ tính đơn **Completed**.",
       "`No order`: chưa mua lần nào. `Loyal`: từ 5 đơn trở lên, đơn cuối cách ngày 30/6/2026 không quá 120 ngày. `At risk`: từ 5 đơn trở lên nhưng đơn cuối đã lâu hơn. "
       "`Occasional`: những khách còn lại.",
       "`Customers`: số khách.", REV_VI],
      dax(c_orders, c_last, group, cust, REVENUE),
      "A group that goes on the rows of a visual must be a **column**, because a measure cannot be used there. The two helper columns use "
      "`CALCULATE` to turn the customer of the row into a filter; without it, everyone would get the totals of the whole company. In `SWITCH`, test "
      "`No order` first and `Loyal` before `At risk`: the first true condition wins.",
      "Nhóm khách nằm trên hàng của visual nên phải là một **cột**, vì measure không đặt lên hàng được. Hai cột phụ dùng `CALCULATE` để biến khách của "
      "dòng thành bộ lọc; thiếu nó, khách nào cũng nhận con số của cả công ty. Trong `SWITCH`, hãy xét `No order` đầu tiên và xét `Loyal` trước "
      "`At risk`: điều kiện đúng đầu tiên sẽ được chọn.",
      ["dim_customer[customer_group]"], ["Customers", "Revenue"], {},
      [wrong_dax("At risk is tested first and swallows the loyal customers", "Xét At risk trước nên khách Loyal bị gom hết vào đó",
                 dax(c_orders, c_last, group.replace('dim_customer[order_count] >= 5 && DaysSince <= 120, "Loyal",\n        dim_customer[order_count] >= 5, "At risk"',
                                                     'dim_customer[order_count] >= 5, "At risk",\n        dim_customer[order_count] >= 5 && DaysSince <= 120, "Loyal"'), cust, REVENUE)),
       wrong_dax("orders of every status are counted", "Đếm đơn ở mọi trạng thái", dax(c_orders.replace(f", {COMPLETED}", ""), c_last.replace(f", {COMPLETED}", ""), group, cust, REVENUE))])
    first = f"dim_customer[first_order] =\nCALCULATE ( MIN ( fact_orders[order_date] ), {COMPLETED} )"
    cohort = 'dim_customer[cohort] =\nIF (\n    ISBLANK ( dim_customer[first_order] ),\n    "No order",\n    YEAR ( dim_customer[first_order] ) & "-Q" & QUARTER ( dim_customer[first_order] )\n)'
    second = ("dim_customer[second_order] =\nVAR FirstOrder = dim_customer[first_order]\nRETURN\n    CALCULATE (\n        MIN ( fact_orders[order_date] ),\n"
              f"        {COMPLETED},\n        fact_orders[order_date] > FirstOrder\n    )")
    size = "Cohort Size = COUNTROWS ( dim_customer )"
    back = ("Back in 90 Days % =\nDIVIDE (\n    COUNTROWS (\n        FILTER (\n            dim_customer,\n            NOT ISBLANK ( dim_customer[second_order] )\n"
            "                && dim_customer[second_order] <= dim_customer[first_order] + 90\n        )\n    ),\n    [Cohort Size]\n)")
    D(224, "second-order-by-cohort", T, "Do New Customers Come Back?", "Khách mới có quay lại không?", "hard", ["cohort", "calculated-column", "retention"],
      "A cohort is a group of customers who started in the same quarter. Comparing cohorts shows whether the customers won lately are as good as "
      "the early ones: how many order a second time within 90 days?",
      "Cohort là nhóm khách bắt đầu mua trong cùng một quý. So các cohort với nhau sẽ thấy khách mới gần đây có tốt bằng khách thời kỳ đầu không: bao "
      "nhiêu người đặt đơn thứ hai trong vòng 90 ngày?",
      ["Create `dim_customer[cohort]`: year and quarter of the first **Completed** order, written like `2024-Q1`. Customers without one get `No order`.",
       "`Cohort Size`: number of customers.",
       "`Back in 90 Days %`: share of the cohort with another Completed order on a **later** day, at most 90 days after the first."],
      ["Tạo `dim_customer[cohort]`: năm và quý của đơn **Completed** đầu tiên, viết theo dạng `2024-Q1`. Khách chưa có đơn nào nhận giá trị `No order`.",
       "`Cohort Size`: số khách.",
       "`Back in 90 Days %`: tỷ lệ khách trong cohort có thêm một đơn Completed vào một ngày **sau đó**, cách đơn đầu không quá 90 ngày."],
      dax(first, cohort, second, size, back),
      "Three small columns are easier to check than one long formula: the first order, its quarter, and the next order after it. `FirstOrder` is stored in "
      "a variable because inside `CALCULATE` the order dates change. Be careful with the last cohort: customers who started in June 2026 have not had 90 "
      "days yet, so their percentage is too low.",
      "Ba cột nhỏ dễ kiểm tra hơn một công thức dài: đơn đầu tiên, quý của đơn đó, và đơn kế tiếp. `FirstOrder` được cất vào biến vì bên trong "
      "`CALCULATE`, ngày đặt hàng thay đổi. Hãy cẩn thận với cohort cuối: khách bắt đầu từ tháng 6/2026 chưa có đủ 90 ngày, nên tỷ lệ của họ thấp hơn "
      "thực tế.",
      ["dim_customer[cohort]"], ["Cohort Size", "Back in 90 Days %"], {},
      [wrong_dax("no 90-day limit: anyone who ever came back counts", "Không giới hạn 90 ngày: quay lại lúc nào cũng được tính",
                 dax(first, cohort, second, size, back.replace("\n                && dim_customer[second_order] <= dim_customer[first_order] + 90", ""))),
       wrong_dax("cohort by sign-up date instead of first order", "Chia cohort theo ngày đăng ký thay vì đơn đầu tiên",
                 dax(first, cohort.replace("YEAR ( dim_customer[first_order] )", "YEAR ( dim_customer[signup_date] )").replace("QUARTER ( dim_customer[first_order] )", "QUARTER ( dim_customer[signup_date] )"), second, size, back))],
      blank_is_zero=True)

    # ============================================================================ topic 5: time intelligence
    T = "pbii-time-intelligence"
    D(225, "fiscal-year-to-date", T, "A Year That Starts in July", "Năm tài chính bắt đầu từ tháng 7", "easy", ["datesytd", "fiscal-year"],
      "UrbanCart's parent company closes its books on 30 June. Its controllers cannot use a running total that restarts in January.",
      "Công ty mẹ của UrbanCart khóa sổ vào ngày 30/6. Bộ phận kiểm soát của họ không dùng được con số lũy kế quay về 0 vào tháng 1.",
      [REV_EN, "`Revenue FYTD`: running total of `Revenue` since the start of the fiscal year, which runs from 1 July to 30 June."],
      [REV_VI, "`Revenue FYTD`: `Revenue` lũy kế từ đầu năm tài chính, tính từ 1/7 đến 30/6."],
      dax(REVENUE, 'Revenue FYTD =\nCALCULATE ( [Revenue], DATESYTD ( dim_date[date], "06-30" ) )'),
      "The second argument of `DATESYTD` is the **last** day of the fiscal year, written month-day. January 2025 therefore contains July to January, "
      "and the total restarts in July. `TOTALYTD ( [Revenue], dim_date[date], \"06-30\" )` returns the same.",
      "Đối số thứ hai của `DATESYTD` là ngày **cuối cùng** của năm tài chính, viết theo dạng tháng-ngày. Vì vậy tháng 1/2025 gồm từ tháng 7 đến tháng 1, "
      "và con số tính lại từ đầu vào tháng 7. `TOTALYTD ( [Revenue], dim_date[date], \"06-30\" )` cho cùng kết quả.",
      ["dim_date[month]"], ["Revenue", "Revenue FYTD"], Y(2025),
      [wrong_dax("calendar year: the total restarts in January", "Tính theo năm dương lịch: lũy kế quay về 0 vào tháng 1", dax(REVENUE, "Revenue FYTD = TOTALYTD ( [Revenue], dim_date[date] )"))])
    period = "VAR Last3Months =\n    DATESBETWEEN (\n        dim_date[date],\n        EDATE ( MIN ( dim_date[date] ), -2 ),\n        MAX ( dim_date[date] )\n    )\nRETURN\n    "
    loose = "VAR Last3Months =\n    DATESINPERIOD ( dim_date[date], MAX ( dim_date[date] ), -3, MONTH )\nRETURN\n    "
    avg3 = "CALCULATE ( AVERAGEX ( VALUES ( dim_date[month_start] ), [Revenue] ), Last3Months )"
    D(226, "three-month-average", T, "Smooth the Line", "Làm mượt đường doanh thu", "medium", ["datesbetween", "averagex", "moving-average"],
      "Monthly revenue jumps up and down, and every meeting starts with a discussion of last month's peak. A three-month average shows where the "
      "line is really going. Months that have not happened yet must stay empty.",
      "Doanh thu theo tháng lên xuống thất thường, và cuộc họp nào cũng mở đầu bằng chuyện tháng trước cao hay thấp. Trung bình ba tháng cho thấy xu "
      "hướng thật. Những tháng chưa tới phải để trống.",
      [REV_EN, "`Revenue 3M Avg`: average monthly `Revenue` of this month and the two before it: three **whole** months, across the turn of the year too. **Blank** when the month has no revenue."],
      [REV_VI, "`Revenue 3M Avg`: trung bình `Revenue` theo tháng của tháng này và hai tháng liền trước: đúng ba tháng **trọn vẹn**, kể cả khi vắt qua năm trước. **Để trống** khi tháng đó chưa có doanh thu."],
      dax(REVENUE, "Revenue 3M Avg =\n" + period + f"IF (\n        NOT ISBLANK ( [Revenue] ),\n        {avg3}\n    )"),
      "`EDATE` goes back two months from the **first** day of the month, so the window always holds three whole months. `DATESINPERIOD ( …, MAX ( dim_date[date] ), -3, MONTH )` "
      "counts back from the **last** day: from 28 February it reaches 28 November, and 29 and 30 November slip in as a fourth month. `AVERAGEX` then gives one value per month. "
      "Use `month_start` and not `month`: the number 12 exists in every year, while a start date names one month of one year. Without the `IF`, July "
      "2026 would still show the average of May and June.",
      "`EDATE` lùi hai tháng từ ngày **đầu** tháng nên khoảng ngày luôn gồm ba tháng trọn vẹn. `DATESINPERIOD ( …, MAX ( dim_date[date] ), -3, MONTH )` thì lùi từ ngày "
      "**cuối**: từ 28/2 về tới 28/11, nên ngày 29 và 30/11 lọt vào và thành tháng thứ tư. Sau đó `AVERAGEX` cho mỗi tháng một giá trị. Hãy dùng `month_start` "
      "thay vì `month`: số 12 có trong năm nào cũng được, còn ngày đầu tháng chỉ đúng một tháng của một năm. Thiếu `IF` thì tháng 7/2026 vẫn hiện "
      "trung bình của tháng 5 và tháng 6.",
      ["dim_date[month]"], ["Revenue", "Revenue 3M Avg"], Y(2026),
      [wrong_dax("the sum of three months, not the average", "Ra tổng ba tháng chứ không phải trung bình",
                 dax(REVENUE, "Revenue 3M Avg =\n" + period + "IF ( NOT ISBLANK ( [Revenue] ), CALCULATE ( [Revenue], Last3Months ) )")),
       wrong_dax("future months are filled with old values", "Tháng chưa tới vẫn bị điền số cũ", dax(REVENUE, "Revenue 3M Avg =\n" + period + avg3)),
       wrong_dax("counting back from the last day: February, April and June get days of a fourth month", "Lùi từ ngày cuối tháng: tháng 2, 4 và 6 dính thêm ngày của tháng thứ tư",
                 dax(REVENUE, "Revenue 3M Avg =\n" + loose + f"IF ( NOT ISBLANK ( [Revenue] ), {avg3} )"))])
    r12 = "Revenue 12M =\nIF (\n    NOT ISBLANK ( [Revenue] ),\n    CALCULATE (\n        [Revenue],\n        DATESBETWEEN ( dim_date[date], EDATE ( MIN ( dim_date[date] ), -11 ), MAX ( dim_date[date] ) )\n    )\n)"
    r12g = ("Revenue 12M Growth % =\nVAR Now = [Revenue 12M]\nVAR YearBefore =\n    CALCULATE ( [Revenue 12M], SAMEPERIODLASTYEAR ( dim_date[date] ) )\nRETURN\n"
            "    IF ( NOT ISBLANK ( Now ), DIVIDE ( Now - YearBefore, YearBefore ) )")
    D(227, "rolling-twelve-months", T, "The Last Twelve Months", "Doanh thu 12 tháng gần nhất", "hard", ["datesbetween", "rolling-total", "growth"],
      "The bank that finances the stock looks at one number: revenue of the last twelve months. Because it always covers a full year, holidays and "
      "campaigns weigh the same in every month of the report.",
      "Ngân hàng cho vay vốn nhập hàng chỉ nhìn một con số: doanh thu 12 tháng gần nhất. Con số này lúc nào cũng gồm trọn một năm, nên dịp lễ và các đợt "
      "khuyến mãi có trọng lượng như nhau ở mọi tháng của báo cáo.",
      [REV_EN, "`Revenue 12M`: `Revenue` of the twelve **whole** months that end with this month.",
       "`Revenue 12M Growth %`: change against the twelve months that ended one year earlier.", "Both are **blank** when the month itself has no revenue."],
      [REV_VI, "`Revenue 12M`: `Revenue` của 12 tháng **trọn vẹn**, kết thúc ở tháng này.",
       "`Revenue 12M Growth %`: mức thay đổi so với 12 tháng kết thúc trước đó đúng một năm.", "Cả hai **để trống** khi chính tháng đó chưa có doanh thu."],
      dax(REVENUE, r12, r12g),
      "`SAMEPERIODLASTYEAR` moves the month on the row back by one year, and `[Revenue 12M]` then builds its own window from there. That is why a "
      "measure can be reused: it always starts from the filters it receives. The window is counted from the first day of the month. Counted from the last day, "
      "28 February 2025 minus twelve months would let 29 February 2024 in. From July on, `Now` is blank and the `IF` keeps the growth from showing −100%.",
      "`SAMEPERIODLASTYEAR` dời tháng trên dòng về trước một năm, rồi `[Revenue 12M]` tự dựng khoảng 12 tháng từ vị trí mới. Đó là lý do nên tái sử dụng "
      "measure: nó luôn tính từ bộ lọc mà nó nhận được. Khoảng ngày được tính từ ngày đầu tháng. Nếu lùi 12 tháng từ ngày cuối 28/2/2025 thì ngày 29/2/2024 sẽ lọt vào. Từ tháng 7, `Now` để trống và `IF` giúp tăng trưởng không hiện −100%.",
      ["dim_date[month]"], ["Revenue 12M", "Revenue 12M Growth %"], Y(2026),
      [wrong_dax("year to date instead of twelve months", "Tính lũy kế từ đầu năm thay vì 12 tháng",
                 dax(REVENUE, "Revenue 12M = IF ( NOT ISBLANK ( [Revenue] ), TOTALYTD ( [Revenue], dim_date[date] ) )", r12g)),
       wrong_dax("compared with the previous month instead of the previous year", "So với tháng liền trước thay vì với năm trước",
                 dax(REVENUE, r12, r12g.replace("SAMEPERIODLASTYEAR ( dim_date[date] )", "DATEADD ( dim_date[date], -1, MONTH )")))])
    run_bad = "Revenue to Date = TOTALYTD ( [Revenue], dim_date[date] )"
    run = "Revenue to Date =\nVAR LastDay = MAX ( dim_date[date] )\nRETURN\n    IF (\n        NOT ISBLANK ( [Revenue] ),\n        CALCULATE ( [Revenue], ALL ( dim_date ), dim_date[date] <= LastDay )\n    )"
    D(228, "running-total-since-launch", T, "Repair: The Total That Restarts", "Sửa công thức: lũy kế bị quay về 0", "medium", ["running-total", "all", "debugging"],
      "The founders want one line that climbs from the first order in January 2024 until today. The formula in the editor runs without an error, but the "
      "line falls back every January. Repair it.",
      "Các nhà sáng lập muốn thấy một đường đi lên từ đơn đầu tiên tháng 1/2024 đến hôm nay. Công thức có sẵn trong khung code chạy không báo lỗi, nhưng "
      "cứ đến tháng 1 là đường này lại rơi xuống. Hãy sửa lại.",
      [REV_EN, "`Revenue to Date`: all `Revenue` from the first day of the data to the end of the quarter on the row. **Blank** for quarters without revenue."],
      [REV_VI, "`Revenue to Date`: toàn bộ `Revenue` từ ngày đầu tiên của dữ liệu đến hết quý của dòng. **Để trống** ở những quý chưa có doanh thu."],
      dax(REVENUE, run),
      "`TOTALYTD` restarts every year by design. For a total over all years, remove the date filters with `ALL ( dim_date )` and add your own condition: "
      "every day up to the last day of the row. `LastDay` is stored first, because after `ALL` the maximum would be the end of the whole table.",
      "`TOTALYTD` được thiết kế để tính lại mỗi năm. Muốn cộng dồn qua mọi năm, hãy gỡ bộ lọc ngày bằng `ALL ( dim_date )` rồi tự viết điều kiện: mọi ngày "
      "tính đến ngày cuối của dòng. `LastDay` phải được lưu trước, vì sau `ALL` thì ngày lớn nhất sẽ là ngày cuối của cả bảng.",
      ["dim_date[year]", "dim_date[quarter]"], ["Revenue", "Revenue to Date"], {},
      [wrong_dax("TOTALYTD restarts every January", "TOTALYTD tính lại từ đầu mỗi tháng 1", dax(REVENUE, run_bad)),
       wrong_dax("the last day is read after ALL: every row shows the grand total", "Lấy ngày cuối sau khi ALL đã gỡ bộ lọc: dòng nào cũng ra tổng chung",
                 dax(REVENUE, "Revenue to Date =\nIF (\n    NOT ISBLANK ( [Revenue] ),\n    CALCULATE ( [Revenue], FILTER ( ALL ( dim_date ), dim_date[date] <= CALCULATE ( MAX ( dim_date[date] ), ALL ( dim_date ) ) ) )\n)"))],
      start=dax(REVENUE, run_bad))
    fair = ("Revenue LY to Date =\nVAR LastOrder =\n    CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )\nRETURN\n    CALCULATE (\n        [Revenue],\n        SAMEPERIODLASTYEAR (\n"
            "            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )\n        )\n    )")
    yoy = "YoY % = DIVIDE ( [Revenue] - [Revenue LY to Date], [Revenue LY to Date] )"
    D(229, "compare-an-unfinished-year", T, "Half a Year against a Full Year", "Nửa năm so với cả năm", "hard", ["sameperiodlastyear", "year-over-year", "filter"],
      "The 2026 report shows a collapse in every channel. But the data ends in June 2026, and the report compares six months with twelve. Some channels may really "
      "be shrinking; right now nobody can tell which.",
      "Báo cáo 2026 cho thấy kênh nào cũng sụt mạnh. Nhưng dữ liệu dừng ở tháng 6/2026, còn báo cáo lại so sáu tháng với mười hai tháng. Có thể có kênh đang "
      "giảm thật, chỉ là lúc này không ai biết đó là kênh nào.",
      [REV_EN, "`Revenue LY to Date`: `Revenue` of 2025, but only up to the same day as the last order in the data (whatever its channel or status).",
       "`YoY %`: change of `Revenue` against `Revenue LY to Date`."],
      [REV_VI, "`Revenue LY to Date`: `Revenue` của năm 2025, nhưng chỉ tính đến đúng ngày tương ứng với đơn cuối cùng trong dữ liệu (không phân biệt kênh hay trạng thái).",
       "`YoY %`: mức thay đổi của `Revenue` so với `Revenue LY to Date`."],
      dax(REVENUE, fair, yoy),
      "First find the last day that has data. `ALL ( fact_orders )` makes it the same for every channel. Then cut the visible days at that date and only "
      "shift what is left back by one year. With the cut, the comparison is January–June against January–June, and it "
      "separates the channels that grow from those that really lose ground.",
      "Trước hết tìm ngày cuối cùng có dữ liệu. `ALL ( fact_orders )` giúp ngày này giống nhau ở mọi kênh. Sau đó cắt các ngày đang thấy ở mốc này rồi mới dời "
      "phần còn lại về một năm trước. Nhờ vậy phép so sánh là tháng 1–6 với tháng 1–6, và bạn tách được kênh đang tăng với kênh "
      "giảm thật.",
      ["dim_channel[channel_name]"], ["Revenue", "Revenue LY to Date", "YoY %"], Y(2026),
      [wrong_dax("six months against the full year 2025", "So sáu tháng với cả năm 2025", dax(REVENUE, "Revenue LY to Date = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )", yoy))])
    D(230, "same-weekday-last-year", T, "Sunday against Sunday", "So Chủ nhật với Chủ nhật", "medium", ["dateadd", "daily-comparison"],
      "The store managers compare daily revenue with last year. 7 June 2026 is a Sunday, 7 June 2025 was a Saturday, so the comparison is off by one weekday. "
      "Retailers go back 364 days instead: exactly 52 weeks.",
      "Các cửa hàng trưởng so doanh thu từng ngày với năm ngoái. Ngày 7/6/2026 là Chủ nhật, còn 7/6/2025 là thứ Bảy, nên phép so bị lệch một thứ trong tuần. "
      "Ngành bán lẻ thường lùi 364 ngày, tức đúng 52 tuần.",
      [REV_EN, "`Revenue 52W Ago`: `Revenue` of the day exactly 364 days earlier."],
      [REV_VI, "`Revenue 52W Ago`: `Revenue` của ngày cách đó đúng 364 ngày."],
      dax(REVENUE, "Revenue 52W Ago =\nCALCULATE ( [Revenue], DATEADD ( dim_date[date], -364, DAY ) )"),
      "`SAMEPERIODLASTYEAR` keeps the date and changes the weekday. `DATEADD` with −364 days keeps the weekday. Use the first for months and quarters, the "
      "second for daily figures. Holidays that move, such as Tết, need their own mapping table: neither formula knows them.",
      "`SAMEPERIODLASTYEAR` giữ nguyên ngày trong tháng nhưng đổi thứ trong tuần. `DATEADD` lùi 364 ngày thì giữ được thứ trong tuần. Dùng cách đầu cho tháng và "
      "quý, cách sau cho số liệu theo ngày. Những dịp thay đổi theo năm như Tết cần một bảng đối chiếu riêng, vì cả hai công thức đều không biết.",
      ["dim_date[date]"], ["Revenue", "Revenue 52W Ago"], {"dim_date[year]": [2026], "dim_date[month]": [6]},
      [wrong_dax("same date, other weekday", "Cùng ngày nhưng khác thứ trong tuần", dax(REVENUE, "Revenue 52W Ago = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )"))])
    units = "SUM ( fact_stock[stock_units] )"
    D(231, "closing-stock", T, "Stock Does Not Add Up over Time", "Tồn kho không cộng theo thời gian", "medium", ["semi-additive", "lastnonblank"],
      "`fact_stock` holds one count per category, taken on the last working day of each month. A quarter contains three counts of the same goods. The report "
      "added them up and showed three times the real stock.",
      "`fact_stock` lưu số đếm tồn kho của từng ngành hàng vào ngày làm việc cuối mỗi tháng. Một quý có ba lần đếm cùng một lô hàng. Báo cáo đã cộng cả ba nên "
      "cho ra lượng tồn gấp ba lần thực tế.",
      ["`Closing Stock`: `stock_units` on the **last day that has a count** within the quarter.", "The Total row shows the latest count of the year. Counting stops in June 2026."],
      ["`Closing Stock`: `stock_units` vào **ngày cuối cùng có số đếm** trong quý.", "Dòng Total hiện lần đếm gần nhất của năm. Số đếm dừng ở tháng 6/2026."],
      dax(f"Closing Stock =\nCALCULATE (\n    {units},\n    LASTNONBLANK ( dim_date[date], CALCULATE ( {units} ) )\n)"),
      "Stock is a balance: it can be added across categories but not across time. `LASTNONBLANK` looks for the last date with a value and `CALCULATE` keeps only "
      "that day. `LASTDATE` is not enough: in the Total row it returns 31 December 2026, a day without a count. Bank balances and headcount work the same way.",
      "Tồn kho là số dư: cộng theo ngành hàng thì được, cộng theo thời gian thì không. `LASTNONBLANK` tìm ngày cuối cùng có giá trị, và `CALCULATE` chỉ giữ lại ngày "
      "đó. Dùng `LASTDATE` là chưa đủ: ở dòng Total nó trả về 31/12/2026, ngày không có số đếm nào. Số dư ngân hàng và số nhân viên cũng tính theo cách này.",
      ["dim_date[quarter]"], ["Closing Stock"], Y(2026),
      [wrong_dax("adds up the three counts of the quarter", "Cộng cả ba lần đếm trong quý", dax(f"Closing Stock = {units}")),
       wrong_dax("LASTDATE takes the last calendar day, which may have no count", "LASTDATE lấy ngày cuối trên lịch, ngày đó có thể không có số đếm",
                 dax(f"Closing Stock = CALCULATE ( {units}, LASTDATE ( dim_date[date] ) )"))],
      extra=["fact_stock"], extra_rels=[STOCK_REL], total=True)

    # ============================================================================ topic 6: interactive reports
    T = "pbii-interactive-reports"
    sh_all = "Share of Selection % =\nDIVIDE (\n    [Revenue],\n    CALCULATE ( [Revenue], ALL ( dim_product[category] ) )\n)"
    D(232, "share-of-the-selection", T, "Repair: Shares That Do Not Reach 100%", "Sửa công thức: tỷ trọng cộng lại không đủ 100%", "medium", ["allselected", "slicer", "debugging"],
      "A reader picks three categories in the slicer and expects shares that add up to 100%. The report still divides by all five categories, so the visible "
      "rows add up to less. The formula in the editor is the current one. Repair it.",
      "Người xem chọn ba ngành hàng trên slicer và mong các tỷ trọng cộng lại thành 100%. Báo cáo vẫn chia cho cả năm ngành nên các dòng đang hiện cộng lại không "
      "đủ. Công thức đang dùng có sẵn trong khung code. Hãy sửa lại.",
      [REV_EN, "`Share of Selection %`: `Revenue` of the category divided by the `Revenue` of the categories **chosen in the slicer**. The Total row shows 1."],
      [REV_VI, "`Share of Selection %`: `Revenue` của ngành chia `Revenue` của các ngành **đang được chọn trên slicer**. Dòng Total bằng 1."],
      dax(REVENUE, sh_all.replace("ALL (", "ALLSELECTED (")),
      "`ALL` removes every filter on the column, the slicer included. `ALLSELECTED` removes the filter that comes from the row and keeps the one from the "
      "slicer. Both are useful: `ALL` answers \"share of the company\", `ALLSELECTED` \"share of what I am looking at\". Say in the title which one is shown.",
      "`ALL` gỡ mọi bộ lọc trên cột, kể cả slicer. `ALLSELECTED` gỡ bộ lọc do dòng tạo ra và giữ lại bộ lọc của slicer. Cả hai đều có ích: `ALL` trả lời \"tỷ trọng trong "
      "toàn công ty\", `ALLSELECTED` trả lời \"tỷ trọng trong phần tôi đang xem\". Hãy ghi rõ trên tiêu đề bạn đang hiện loại nào.",
      ["dim_product[category]"], ["Revenue", "Share of Selection %"], {"dim_date[year]": [2025], "dim_product[category]": ["Beauty", "Electronics", "Fashion"]},
      [wrong_dax("ALL ignores the slicer: the shares refer to all five categories", "ALL bỏ qua slicer: tỷ trọng tính trên cả năm ngành", dax(REVENUE, sh_all)),
       wrong_dax("the row filter stays: 100% everywhere", "Bộ lọc của dòng vẫn còn: ô nào cũng 100%",
                 dax(REVENUE, "Share of Selection % = DIVIDE ( [Revenue], CALCULATE ( [Revenue], VALUES ( dim_product[category] ) ) )"))],
      total=True, start=dax(REVENUE, sh_all))
    aov = "Average Order Value = DIVIDE ( [Revenue], [Orders] )"
    pick = 'Selected Metric =\nSWITCH (\n    SELECTEDVALUE ( metric_list[metric_name], "Revenue" ),\n    "Revenue", [Revenue],\n    "Orders", [Orders],\n    "Average Order Value", [Average Order Value]\n)'
    D(233, "one-chart-three-metrics", T, "One Chart, Three Metrics", "Một biểu đồ, ba chỉ số", "medium", ["switch", "selectedvalue", "disconnected-table"],
      "Three almost identical charts fill the page. Replace them with one: the reader picks the metric from `metric_list`, a small table that is not connected to "
      "the model. For grading, the metric names are on the rows instead of in a slicer.",
      "Trang báo cáo có ba biểu đồ gần như giống hệt nhau. Hãy thay bằng một biểu đồ: người xem chọn chỉ số từ `metric_list`, một bảng nhỏ không nối với model. Để chấm "
      "bài, tên chỉ số được đặt lên hàng thay vì nằm trong slicer.",
      [REV_EN, "`Orders`: number of Completed orders. `Average Order Value`: `Revenue` / `Orders`.",
       "`Selected Metric`: the value of the metric on the row. When no single metric is chosen, as in the Total row, show `Revenue`."],
      [REV_VI, "`Orders`: số đơn Completed. `Average Order Value`: `Revenue` / `Orders`.",
       "`Selected Metric`: giá trị của chỉ số trên dòng. Khi không có đúng một chỉ số được chọn, như ở dòng Total, hãy hiện `Revenue`."],
      dax(REVENUE, ORDERS, aov, pick),
      "The table does not filter any order. It only carries the choice, and `SELECTEDVALUE` reads it. Its second argument is the answer when several metrics, or "
      "none, are chosen. Without it the chart is empty when the page opens. In Power BI Desktop, a **field parameter** does the same job without DAX and "
      "keeps the number format of each measure.",
      "Bảng này không lọc đơn hàng nào. Nó chỉ mang lựa chọn của người xem, và `SELECTEDVALUE` đọc lựa chọn đó. Đối số thứ hai là câu trả lời khi có nhiều chỉ số "
      "được chọn, hoặc chưa chọn gì. Thiếu nó, biểu đồ sẽ trống khi vừa mở trang. Trong Power BI Desktop, **field parameter** làm được việc này mà không cần viết DAX "
      "và giữ đúng định dạng số của từng measure.",
      ["metric_list[metric_name]"], ["Selected Metric"], Y(2025),
      [wrong_dax("no default: the Total is empty", "Thiếu giá trị mặc định: dòng Total để trống", dax(REVENUE, ORDERS, aov, pick.replace(', "Revenue" ),', " ),"))),
       wrong_dax("orders of every status", "Đếm đơn ở mọi trạng thái", dax(REVENUE, "Orders = COUNTROWS ( fact_orders )", aov, pick))],
      extra=["metric_list"], total=True)
    target = "Target =\nCALCULATE (\n    SUM ( fact_target[target_amount] ),\n    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )\n)"
    ach = "Achievement % = DIVIDE ( [Revenue], [Target] )"
    status = 'Status =\nSWITCH (\n    TRUE (),\n    ISBLANK ( [Target] ), "No target",\n    [Achievement %] >= 1, "On target",\n    [Achievement %] >= 0.95, "Close",\n    "Behind"\n)'
    head = 'Headline =\nVAR Region = SELECTEDVALUE ( dim_customer[region] )\nRETURN\n    IF (\n        ISBLANK ( [Target] ),\n        Region & ": no target",\n        Region & ": " & FORMAT ( [Achievement %], "0.0%" ) & " of target"\n    )'
    D(234, "a-headline-that-writes-itself", T, "A Headline That Writes Itself", "Tiêu đề tự viết theo số liệu", "medium", ["selectedvalue", "format", "switch"],
      "Managers read the title and skip the chart. So the title should give the answer: \"North: 97.3% of target\". One region, *Unknown*, has revenue but no target, and "
      "nobody should be blamed for that.",
      "Các quản lý thường chỉ đọc tiêu đề rồi bỏ qua biểu đồ. Vậy tiêu đề nên nói luôn câu trả lời: \"North: 97.3% of target\". Có một vùng là *Unknown* có doanh thu nhưng "
      "không có chỉ tiêu, và không nên báo đỏ vùng này.",
      [REV_EN + " `Target`: the target of the region on the row (`fact_target` has no relationship with the region). `Achievement %`: `Revenue` / `Target`.",
       "`Status`: `On target` from 100%, `Close` from 95%, `Behind` below that, `No target` when there is no target.",
       "`Headline`: `<region>: <achievement> of target`, with one decimal (format `0.0%`), or `<region>: no target`."],
      [REV_VI + " `Target`: chỉ tiêu của vùng trên dòng (`fact_target` không có quan hệ với vùng). `Achievement %`: `Revenue` / `Target`.",
       "`Status`: `On target` từ 100%, `Close` từ 95%, `Behind` nếu thấp hơn, `No target` khi không có chỉ tiêu.",
       "`Headline`: `<vùng>: <tỷ lệ đạt> of target`, lấy một chữ số thập phân (định dạng `0.0%`), hoặc `<vùng>: no target`."],
      dax(REVENUE, target, ach, status, head),
      "A blank achievement is not \"behind\", but `BLANK () >= 0.95` is false and `SWITCH` falls through to the last answer. Test for the missing target first. "
      "`FORMAT` returns text, which is fine for a title and wrong for a column you want to sort or add up. Use `Headline` in Format > Title > fx, and a similar "
      "measure that returns a colour for conditional formatting.",
      "Tỷ lệ để trống không có nghĩa là \"Behind\", nhưng `BLANK () >= 0.95` là sai nên `SWITCH` rơi xuống đáp án cuối. Hãy xét trường hợp thiếu chỉ tiêu trước tiên. "
      "`FORMAT` trả về text: hợp với tiêu đề, nhưng không dùng cho cột cần sắp xếp hoặc cộng. Dùng `Headline` ở Format > Title > fx, và viết một measure tương tự trả về mã "
      "màu cho conditional formatting.",
      ["dim_customer[region]"], ["Achievement %", "Status", "Headline"], {**Y(2025), "dim_date[quarter]": ["Q3"]},
      [wrong_dax("the region without a target is reported as Behind", "Vùng không có chỉ tiêu bị báo là Behind", dax(REVENUE, target, ach, status.replace('\n    ISBLANK ( [Target] ), "No target",', ""), head)),
       wrong_dax("the lower limit is tested first: nobody is ever On target", "Xét mốc thấp trước: không vùng nào được On target",
                 dax(REVENUE, target, ach, status.replace('[Achievement %] >= 1, "On target",\n    [Achievement %] >= 0.95, "Close"', '[Achievement %] >= 0.95, "Close",\n    [Achievement %] >= 1, "On target"'), head))],
      extra=["fact_target"], extra_rels=[TARGET_REL])

    # ============================================================================ topic 7: performance and security
    T = "pbii-performance-security"
    slow = ("Large Orders =\nCOUNTROWS (\n    FILTER (\n        fact_orders,\n        fact_orders[status] = \"Completed\"\n            && fact_orders[sales_amount]\n                > 2\n                    * CALCULATE (\n"
            "                        AVERAGE ( fact_orders[sales_amount] ),\n                        ALLEXCEPT ( fact_orders, fact_orders[customer_id] ),\n                        fact_orders[status] = \"Completed\"\n                    )\n    )\n)")
    c_avg = f"dim_customer[average_order] =\nCALCULATE ( AVERAGE ( fact_orders[sales_amount] ), {COMPLETED} )"
    c_size = 'fact_orders[order_size] =\nIF (\n    fact_orders[sales_amount] > 2 * RELATED ( dim_customer[average_order] ),\n    "Large",\n    "Normal"\n)'
    D(235, "a-measure-that-takes-too-long", T, "Repair: The Measure That Takes Too Long", "Sửa công thức: measure chạy quá lâu", "hard", ["performance", "calculated-column", "related"],
      "Fraud control reviews every order that is more than twice as large as the customer's own average. The measure in the editor gives the right number, but it "
      "calculates that average again for **every order**, and it cannot be used as a slicer. Move the work into columns that are calculated once, during the refresh.",
      "Bộ phận chống gian lận xem lại mọi đơn lớn hơn hai lần mức trung bình của chính khách đó. Measure có sẵn trong khung code cho ra số đúng, nhưng nó tính lại mức "
      "trung bình cho **từng đơn hàng**, và cũng không dùng làm slicer được. Hãy chuyển phần việc này vào các cột, chỉ tính một lần lúc refresh.",
      ["Create `dim_customer[average_order]`: average `sales_amount` of the customer's Completed orders, over all years.",
       "Create `fact_orders[order_size]`: `Large` when `sales_amount` is **above 2 ×** the average of its customer, otherwise `Normal`.",
       "`Orders`: number of Completed orders.", REV_EN],
      ["Tạo `dim_customer[average_order]`: `sales_amount` trung bình của các đơn Completed của khách, tính trên mọi năm.",
       "Tạo `fact_orders[order_size]`: `Large` khi `sales_amount` **lớn hơn 2 ×** mức trung bình của khách đó, còn lại là `Normal`.",
       "`Orders`: số đơn Completed.", REV_VI],
      dax(c_avg, c_size, ORDERS, REVENUE),
      "There are thousands of orders but only a few hundred customers. The column computes the average once per customer, and `RELATED` reads it for each order. The price: "
      "columns take memory and do **not** react to slicers. Here that is what we want, because the average covers all years. A column with two different values also "
      "compresses very well. In Power BI Desktop, View > Performance Analyzer shows how long each visual takes before and after.",
      "Có hàng nghìn đơn nhưng chỉ vài trăm khách. Cột tính mức trung bình một lần cho mỗi khách, rồi `RELATED` đọc lại cho từng đơn. Cái giá phải trả: cột tốn bộ nhớ và "
      "**không** đổi theo slicer. Ở bài này thế là đúng ý, vì mức trung bình tính trên mọi năm. Cột chỉ có hai giá trị khác nhau cũng nén rất tốt. Trong Power BI Desktop, "
      "View > Performance Analyzer cho biết mỗi visual mất bao lâu, trước và sau khi sửa.",
      ["fact_orders[order_size]"], ["Orders", "Revenue"], {},
      [wrong_dax("without CALCULATE the column holds the average of the whole company", "Thiếu CALCULATE: cột chứa mức trung bình của cả công ty",
                 dax("dim_customer[average_order] = AVERAGE ( fact_orders[sales_amount] )", c_size, ORDERS, REVENUE)),
       wrong_dax("the average includes cancelled and returned orders", "Mức trung bình tính cả đơn hủy và đơn trả",
                 dax("dim_customer[average_order] = CALCULATE ( AVERAGE ( fact_orders[sales_amount] ) )", c_size, ORDERS, REVENUE))],
      start=dax(slow))
    access = "TREATAS ( VALUES ( user_access[region] ), dim_customer[region] )"
    vis = f"Visible Revenue = CALCULATE ( [Revenue], {access} )"
    vshare = "Visible Share % = DIVIDE ( [Visible Revenue], [Revenue] )"
    D(236, "who-sees-what", T, "Check the Access List before Publishing", "Kiểm tra quyền xem trước khi publish", "medium", ["row-level-security", "treatas"],
      "Next week the report gets row-level security: each manager will only see the regions listed for them in `user_access`. A mistake in this list shows one manager "
      "the figures of another. Build the check table that IT and Sales will sign off.",
      "Tuần sau báo cáo sẽ bật row-level security: mỗi quản lý chỉ xem được các vùng ghi cho họ trong `user_access`. Sai một dòng trong danh sách này là người này thấy "
      "số liệu của người kia. Hãy lập bảng đối chiếu để IT và phòng bán hàng cùng xác nhận.",
      [REV_EN, "`Visible Revenue`: `Revenue` of all regions listed for the person on the row. One person can have **several** regions.",
       "`Visible Share %`: `Visible Revenue` divided by the `Revenue` of the whole company."],
      [REV_VI, "`Visible Revenue`: `Revenue` của mọi vùng được ghi cho người trên dòng. Một người có thể phụ trách **nhiều** vùng.",
       "`Visible Share %`: `Visible Revenue` chia `Revenue` của toàn công ty."],
      dax(REVENUE, vis, vshare),
      "`VALUES ( user_access[region] )` returns every region of the person, and `TREATAS` turns the list into a filter on `dim_customer`. `SELECTEDVALUE` only works "
      "for people with exactly one region and returns blank for the others. In Power BI Desktop the rule itself goes into Modeling > Manage roles, with "
      "`USERPRINCIPALNAME ()` for the person who is signed in. Compare **View as** with this table before you publish.",
      "`VALUES ( user_access[region] )` trả về mọi vùng của người đó, và `TREATAS` biến danh sách này thành bộ lọc trên `dim_customer`. `SELECTEDVALUE` chỉ đúng với người "
      "có đúng một vùng, những người khác sẽ bị để trống. Trong Power BI Desktop, quy tắc được viết ở Modeling > Manage roles, dùng `USERPRINCIPALNAME ()` để lấy người "
      "đang đăng nhập. Hãy so kết quả của **View as** với bảng này trước khi publish.",
      ["user_access[email]"], ["Visible Revenue", "Visible Share %"], Y(2025),
      [wrong_dax("SELECTEDVALUE: people with two or more regions see nothing", "SELECTEDVALUE: người có từ hai vùng trở lên không thấy gì",
                 dax(REVENUE, "Visible Revenue =\nVAR MyRegion = SELECTEDVALUE ( user_access[region] )\nRETURN\n    CALCULATE ( [Revenue], dim_customer[region] = MyRegion )", vshare)),
       wrong_dax("the list filters nothing: everyone sees the whole company", "Danh sách không lọc gì: ai cũng thấy cả công ty", dax(REVENUE, "Visible Revenue = [Revenue]", vshare))],
      extra=["user_access"])
    return P
