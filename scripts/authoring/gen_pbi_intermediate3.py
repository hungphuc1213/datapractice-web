# scripts/authoring/gen_pbi_intermediate3.py
"""Topic 8 of Intermediate Power BI: the capstone, one report for the board in four exercises (scorecard, customers, stock,
recommendation). Written by gen_pbi_intermediate.py, which owns the formats; this file only holds the problems."""

from __future__ import annotations

from typing import Any

from gen_pbi_fundamentals import dax, wrong_dax
from gen_pbi_intermediate import P2, REV_EN, REV_VI, REVENUE, STAR, TARGET_REL
from gen_pbi_intermediate2 import STOCK_REL, Y

LAST = "CALCULATE ( MAX ( fact_orders[order_date] ), ALL ( fact_orders ) )"
LY = (f"Revenue LY to Date =\nVAR LastOrder = {LAST}\nRETURN\n    CALCULATE (\n        [Revenue],\n        SAMEPERIODLASTYEAR (\n"
      "            FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )\n        )\n    )")
TARGET = (f"Target to Date =\nVAR LastOrder = {LAST}\nRETURN\n    CALCULATE (\n        SUM ( fact_target[target_amount] ),\n"
          "        TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] ),\n        FILTER ( VALUES ( dim_date[date] ), dim_date[date] <= LastOrder )\n    )")
TARGET_EN = "`Target to Date`: targets of the months that already have orders (January to June). `fact_target` has no relationship with the region."
TARGET_VI = "`Target to Date`: chỉ tiêu của những tháng đã có đơn hàng (tháng 1 đến tháng 6). `fact_target` không có quan hệ với vùng."


def problems() -> list[P2]:
    P: list[P2] = []
    T, region = "pbii-capstone", "dim_customer[region]"

    def D(num, slug, title, title_vi, diff, tags, ctx, ctx_vi, req, req_vi, sol, walk, walk_vi, rows, values, wrong=(), extra=(), **kw):  # type: ignore[no-untyped-def]
        flt: dict[str, list[Any]] = Y(2026)
        P.append(P2(num, slug, T, title, title_vi, diff, tags, "dax", [*STAR, *extra], ctx, ctx_vi, req, req_vi, sol, walk, walk_vi,
                    wrong=list(wrong), rows=rows, values=values, filters=flt, total=True, **kw))

    # ------------------------------------------------------------------------------------------ 1. the scorecard
    ach = ("Achievement % =\nVAR RevenueWithTarget =\n    SUMX (\n        VALUES ( dim_customer[region] ),\n        IF ( NOT ISBLANK ( [Target to Date] ), [Revenue] )\n    )\n"
           "RETURN\n    DIVIDE ( RevenueWithTarget, [Target to Date] )")
    growth = "Growth % = DIVIDE ( [Revenue] - [Revenue LY to Date], [Revenue LY to Date] )"
    D(237, "the-board-scorecard", "Part 1: Did We Reach the Target?", "Phần 1: Công ty có đạt chỉ tiêu không?", "medium", ["treatas", "sumx", "sameperiodlastyear"],
      "It is July 2026 and the board meets on Friday. The first table of the report must answer one question: how did the first half of the year go? The draft says the "
      "company reached 100.9% of the target. The finance director does not believe it, because the revenue of the region *Unknown* is in there, and nobody ever set a target for it.",
      "Tháng 7/2026, thứ Sáu này ban giám đốc họp. Bảng đầu tiên của báo cáo phải trả lời một câu: nửa đầu năm kết quả ra sao? Bản nháp ghi công ty đạt 100,9% chỉ tiêu. Giám "
      "đốc tài chính không tin, vì trong đó có cả doanh thu của vùng *Unknown*, một vùng chưa từng được giao chỉ tiêu.",
      [REV_EN, TARGET_EN, "`Achievement %`: revenue / target, counting only the revenue of regions **that have a target**, in the Total row too. Blank for a region without a target.",
       "`Growth %`: growth against the same six months of 2025, all regions included."],
      [REV_VI, TARGET_VI, "`Achievement %`: doanh thu / chỉ tiêu, chỉ tính doanh thu của những vùng **có chỉ tiêu**, kể cả ở dòng Total. Vùng không có chỉ tiêu thì để trống.",
       "`Growth %`: tăng trưởng so với đúng sáu tháng đó của năm 2025, tính mọi vùng."],
      dax(REVENUE, TARGET, LY, ach, growth),
      "Both sides of a ratio must cover the same scope. `SUMX` visits the regions one by one and only adds the revenue of those with a target, so the Total compares three regions with "
      "the targets of three regions. The result drops from 100.9% to 99.9%: small in size, but \"reached\" becomes \"missed\". The target is cut at the last order date for the "
      "same reason. Six months of revenue against twelve months of target would show about 40%.",
      "Tử số và mẫu số của một tỷ lệ phải cùng phạm vi. `SUMX` đi qua từng vùng và chỉ cộng doanh thu của vùng có chỉ tiêu, nên dòng Total so ba vùng với chỉ tiêu của đúng ba vùng "
      "đó. Kết quả giảm từ 100,9% xuống 99,9%: chênh rất ít, nhưng \"đạt\" đã thành \"chưa đạt\". Chỉ tiêu được cắt ở ngày có đơn cuối cùng cũng vì lý do này. Nếu lấy sáu tháng doanh thu "
      "chia cho mười hai tháng chỉ tiêu, bạn sẽ chỉ thấy khoảng 40%.",
      [region], ["Revenue", "Target to Date", "Achievement %", "Growth %"],
      [wrong_dax("the Total includes revenue of a region without a target", "Dòng Total tính cả doanh thu của vùng không có chỉ tiêu",
                 dax(REVENUE, TARGET, LY, "Achievement % = IF ( NOT ISBLANK ( [Target to Date] ), DIVIDE ( [Revenue], [Target to Date] ) )", growth)),
       wrong_dax("six months of revenue against the target of the whole year", "Lấy sáu tháng doanh thu so với chỉ tiêu cả năm",
                 dax(REVENUE, "Target to Date =\nCALCULATE (\n    SUM ( fact_target[target_amount] ),\n    TREATAS ( VALUES ( dim_customer[region] ), fact_target[region] )\n)", LY, ach, growth)),
       wrong_dax("growth against the whole of 2025", "Tăng trưởng so với cả năm 2025",
                 dax(REVENUE, TARGET, "Revenue LY to Date = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )", ach, growth))],
      extra=["fact_target"], extra_rels=[TARGET_REL])

    # ------------------------------------------------------------------------------------------ 2. the customers
    lost = "SUMX (\n    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue] ) ),\n    [Revenue LY to Date]\n)"
    gained = "Gained = \nSUMX (\n    FILTER ( VALUES ( dim_customer[customer_id] ), ISBLANK ( [Revenue LY to Date] ) ),\n    [Revenue]\n)".replace("= \n", "=\n")
    change = "Change = [Revenue] - [Revenue LY to Date]"
    kept = "Kept = [Change] - [Lost] - [Gained]"
    D(238, "where-the-revenue-went", "Part 2: Where Did the Revenue Go?", "Phần 2: Doanh thu đã đi đâu?", "hard", ["filter", "sumx", "customer-analysis"],
      "Revenue is down 10.9% on the first half of 2025. \"Customers spend less\" is the explanation everybody repeats. Check it: split the change into customers who stopped buying, customers "
      "who came in, and customers who bought in both periods.",
      "Doanh thu giảm 10,9% so với nửa đầu năm 2025. Ai cũng giải thích là \"khách chi ít đi\". Hãy kiểm tra điều đó: tách phần chênh lệch thành khách đã ngừng mua, khách mới có trong kỳ này, và khách mua ở "
      "cả hai kỳ.",
      [REV_EN + " Compare January–June 2026 with January–June 2025.", "`Change`: `Revenue` minus the revenue of the same period of 2025.",
       "`Lost`: revenue in the 2025 period of customers with no `Revenue` in the 2026 period, as a **negative** number.",
       "`Gained`: `Revenue` of customers who had none in the 2025 period.", "`Kept`: the change that comes from customers with revenue in both periods. `Lost` + `Gained` + `Kept` = `Change`."],
      [REV_VI + " So tháng 1–6/2026 với tháng 1–6/2025.", "`Change`: `Revenue` trừ doanh thu cùng kỳ 2025.",
       "`Lost`: doanh thu ở kỳ 2025 của những khách không có `Revenue` ở kỳ 2026, ghi là số **âm**.",
       "`Gained`: `Revenue` của những khách không có doanh thu ở kỳ 2025.", "`Kept`: phần chênh lệch đến từ khách có doanh thu ở cả hai kỳ. `Lost` + `Gained` + `Kept` = `Change`."],
      dax(REVENUE, LY, change, "Lost =\n-" + lost, gained, kept),
      "`FILTER` over the customers calls both measures once per customer: context transition does the work. Customers who kept buying spent slightly **more** (+10.9 million). The drop comes from "
      "customers who left: −408.0 million, and only 321.2 million came in to replace them. That changes the advice completely, from \"offer discounts\" to \"bring people back\". `Kept` is calculated as "
      "the rest, so the three parts always add up. Use `VALUES ( dim_customer[customer_id] )`, not `VALUES ( fact_orders[customer_id] )`: the latter only knows customers with an order in "
      "2026, so most of those who left would be missing.",
      "`FILTER` đi qua từng khách và gọi cả hai measure cho mỗi khách, nhờ context transition. Khách ở lại thật ra chi **nhiều hơn** một chút (+10,9 triệu). Doanh thu giảm là do khách rời đi: −408,0 triệu, "
      "trong khi khách mới chỉ bù được 321,2 triệu. Lời khuyên vì thế đổi hẳn, từ \"giảm giá\" sang \"kéo khách quay lại\". `Kept` được tính là phần còn lại nên ba phần luôn cộng đúng bằng tổng. Hãy dùng "
      "`VALUES ( dim_customer[customer_id] )`, đừng dùng `VALUES ( fact_orders[customer_id] )`: bảng sau chỉ biết những khách có đơn trong năm 2026, nên phần lớn khách đã rời đi sẽ bị sót.",
      [region], ["Change", "Lost", "Gained", "Kept"],
      [wrong_dax("fact_orders only knows customers with an order in 2026: most lost customers are missing", "fact_orders chỉ biết khách có đơn trong năm 2026: sót phần lớn khách đã rời đi",
                 dax(REVENUE, LY, change, "Lost =\n-" + lost.replace("dim_customer[customer_id]", "fact_orders[customer_id]"), gained, kept)),
       wrong_dax("compares with the whole of 2025: far too many customers look lost", "So với cả năm 2025: quá nhiều khách bị coi là đã rời đi",
                 dax(REVENUE, "Revenue LY to Date = CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )", change, "Lost =\n-" + lost, gained, kept)),
       wrong_dax("Lost is positive, so the parts no longer add up", "Lost là số dương nên các phần cộng lại không khớp", dax(REVENUE, LY, change, "Lost =\n" + lost, gained, kept))])

    # ------------------------------------------------------------------------------------------ 3. the stock
    units = "SUM ( fact_stock[stock_units] )"
    closing = (f"Closing Stock =\nCALCULATE (\n    {units},\n    LASTNONBLANK ( dim_date[date], CALCULATE ( {units} ) ),\n"
               "    TREATAS ( VALUES ( dim_product[category] ), fact_stock[category] )\n)")
    monthly = (f"Avg Monthly Units =\nVAR LastOrder = {LAST}\nRETURN\n    CALCULATE (\n        SUM ( fact_orders[quantity] ),\n        fact_orders[status] = \"Completed\",\n"
               "        DATESINPERIOD ( dim_date[date], LastOrder, -12, MONTH )\n    ) / 12")
    cover = "Months of Cover = DIVIDE ( [Closing Stock], [Avg Monthly Units] )"
    advice = 'Purchasing =\nSWITCH (\n    TRUE (),\n    [Months of Cover] > 24, "Stop buying",\n    [Months of Cover] > 12, "Buy less",\n    "Keep buying"\n)'
    D(239, "months-of-stock", "Part 3: How Long Will the Stock Last?", "Phần 3: Hàng trong kho bán được bao lâu?", "medium", ["lastnonblank", "datesinperiod", "switch"],
      "Purchasing wants money for new goods. Before saying yes, the board asks how long the goods already in the warehouses will last at the current pace of sales. Christmas sells more than spring, so the pace must "
      "come from a full year.",
      "Phòng mua hàng xin tiền nhập thêm hàng. Trước khi duyệt, ban giám đốc hỏi: với tốc độ bán hiện tại, hàng trong kho bán được bao lâu nữa? Cuối năm luôn bán chạy hơn mùa xuân, nên tốc độ bán phải tính trên "
      "trọn một năm.",
      ["`Closing Stock`: `stock_units` on the last day that has a count. `fact_stock` has no relationship with `dim_product`, so pass the category on yourself.", "`Avg Monthly Units`: `quantity` of **Completed** orders in the 12 months up to the last order date (July 2025 to June 2026), divided by 12.",
       "`Months of Cover`: `Closing Stock` / `Avg Monthly Units`.", "`Purchasing`: `Stop buying` above 24 months, `Buy less` above 12, otherwise `Keep buying`."],
      ["`Closing Stock`: `stock_units` vào ngày cuối cùng có số đếm. `fact_stock` không có quan hệ với `dim_product`, nên bạn phải tự truyền ngành hàng sang.", "`Avg Monthly Units`: `quantity` của các đơn **Completed** trong 12 tháng tính đến ngày có đơn cuối cùng (tháng 7/2025 đến tháng 6/2026), chia 12.",
       "`Months of Cover`: `Closing Stock` / `Avg Monthly Units`.", "`Purchasing`: `Stop buying` khi trên 24 tháng, `Buy less` khi trên 12 tháng, còn lại là `Keep buying`."],
      dax(closing, monthly, cover, advice),
      "Two kinds of numbers meet here. Stock is a balance, so take the last count. Units sold are a flow, so add them up over a period. The period has to start from the last order date. "
      "`MAX ( dim_date[date] )` is 31 December 2026, and twelve months back from there contain only six months of sales. `DATESINPERIOD` is safe here because 30 June minus twelve "
      "months is again 30 June, so the window starts on 1 July.",
      "Bài này ghép hai loại số khác nhau. Tồn kho là số dư nên lấy lần đếm cuối. Số lượng bán là dòng chảy nên phải cộng theo thời gian. Mốc kết thúc phải là ngày có đơn cuối cùng. `MAX ( dim_date[date] )` là "
      "31/12/2026, lùi mười hai tháng từ đó chỉ có sáu tháng bán hàng. Ở đây dùng `DATESINPERIOD` được, vì 30/6 lùi mười hai tháng vẫn là 30/6, nên cửa sổ bắt đầu đúng ngày 1/7.",
      ["dim_product[category]"], ["Closing Stock", "Avg Monthly Units", "Months of Cover", "Purchasing"],
      [wrong_dax("the window ends on 31 December 2026: only six months of sales, divided by 12", "Cửa sổ kết thúc ngày 31/12/2026: chỉ có sáu tháng bán hàng mà vẫn chia 12",
                 dax(closing, monthly.replace(LAST, "MAX ( dim_date[date] )"), cover, advice)),
       wrong_dax("adds up six counts of the same goods", "Cộng sáu lần đếm của cùng một lô hàng", dax(f"Closing Stock =\nCALCULATE (\n    {units},\n    TREATAS ( VALUES ( dim_product[category] ), fact_stock[category] )\n)", monthly, cover, advice)),
       wrong_dax("cancelled and returned orders count as sold", "Tính cả đơn hủy và đơn trả là đã bán", dax(closing, monthly.replace('        fact_orders[status] = "Completed",\n', ""), cover, advice))],
      extra=["fact_stock"], extra_rels=[STOCK_REL])

    # ------------------------------------------------------------------------------------------ 4. the recommendation
    lost_rev = "Lost Revenue =\n" + lost
    gap = ("Gap to Target =\nSUMX (\n    VALUES ( dim_customer[region] ),\n    IF (\n        NOT ISBLANK ( [Target to Date] ),\n        MAX ( [Target to Date] - [Revenue], 0 )\n    )\n)")
    needed = "Win-back Needed % =\nIF (\n    HASONEVALUE ( dim_customer[region] ) && NOT ISBLANK ( [Gap to Target] ),\n    DIVIDE ( [Gap to Target], [Lost Revenue] )\n)"
    rec = ('Recommendation =\nIF (\n    HASONEVALUE ( dim_customer[region] ),\n    SWITCH (\n        TRUE (),\n        ISBLANK ( [Target to Date] ), "Assign a region",\n        [Gap to Target] = 0, "Stay on plan",\n'
           '        [Win-back Needed %] <= 0.1, "Win back customers",\n        "Win back and find new customers"\n    )\n)')
    D(240, "one-line-per-region", "Part 4: What Should We Do?", "Phần 4: Nên làm gì tiếp theo?", "hard", ["sumx", "switch", "hasonevalue"],
      "The last table is the one the board will remember. For each region it says how much is missing, how much of the lost revenue would have to return to close the gap, and what to do. Bringing back up to "
      "10% of the lost revenue is realistic for UrbanCart. Beyond that, a region also needs new customers.",
      "Bảng cuối cùng là bảng ban giám đốc sẽ nhớ. Với mỗi vùng, nó cho biết còn thiếu bao nhiêu, phải kéo lại bao nhiêu phần doanh thu đã mất thì bù đủ, và nên làm gì. Với UrbanCart, kéo lại tối đa 10% doanh thu đã "
      "mất là khả thi. Cần nhiều hơn thế thì vùng đó phải tìm thêm khách mới.",
      [REV_EN + " " + TARGET_EN, "`Gap to Target`: `Target to Date` − `Revenue`, or 0 when the region is ahead. Blank without a target. The **Total** adds up the gaps of the regions: a surplus in one region does not close "
       "the gap of another.",
       "`Win-back Needed %`: `Gap to Target` / revenue in January–June 2025 of the customers with no `Revenue` in January–June 2026. Blank without a target and in the Total row.",
       "`Recommendation`: no target → `Assign a region`; gap 0 → `Stay on plan`; needed up to and including 10% → `Win back customers`; above → `Win back and find new customers`. Blank in the Total row."],
      [REV_VI + " " + TARGET_VI, "`Gap to Target`: `Target to Date` − `Revenue`, bằng 0 nếu vùng đã vượt chỉ tiêu. Để trống khi không có chỉ tiêu. Dòng **Total** cộng phần thiếu của các vùng: vùng này dư không bù được cho vùng khác.",
       "`Win-back Needed %`: `Gap to Target` / doanh thu tháng 1–6/2025 của những khách không có `Revenue` trong tháng 1–6/2026. Để trống khi không có chỉ tiêu và ở dòng Total.",
       "`Recommendation`: không có chỉ tiêu → `Assign a region`; thiếu 0 → `Stay on plan`; cần đến 10% trở xuống → `Win back customers`; hơn 10% → `Win back and find new customers`. Dòng Total để trống."],
      dax(REVENUE, TARGET, LY, lost_rev, gap, needed, rec),
      "Each part repeats something you know: `TREATAS` for the target, the fair comparison with last year, customers who left, and a `SUMX` that makes the Total the sum of its rows. Without `SUMX` the Total "
      "nets North's surplus against Central's gap, and 13.8 million of missing revenue shrinks to almost nothing. The rules in `SWITCH` are read from top to bottom, so the region without a target must "
      "come first. The percentage stays empty in the Total: 3.4% for the whole company would hide that Central needs 14.8%. The 10% is an assumption, not a result: write it on the page, next to the table.",
      "Từng phần đều là kiến thức đã học: `TREATAS` cho chỉ tiêu, so sánh công bằng với năm trước, khách đã rời đi, và `SUMX` để dòng Total bằng tổng các dòng. Không có `SUMX`, phần dư của miền Bắc bị trừ vào phần thiếu của "
      "miền Trung, và 13,8 triệu còn thiếu gần như biến mất. `SWITCH` xét từ trên xuống, nên vùng không có chỉ tiêu phải đứng đầu. Tỷ lệ ở dòng Total để trống, vì con số 3,4% của cả công ty sẽ che mất việc miền Trung cần tới 14,8%. Mức 10% là giả định, không phải kết quả tính ra: hãy ghi nó ngay trên trang, cạnh "
      "bảng này.",
      [region], ["Gap to Target", "Win-back Needed %", "Recommendation"],
      [wrong_dax("the Total nets the surplus of one region against the gap of another", "Dòng Total lấy phần dư của vùng này trừ vào phần thiếu của vùng khác",
                 dax(REVENUE, TARGET, LY, lost_rev, "Gap to Target =\nIF (\n    NOT ISBLANK ( [Target to Date] ),\n    MAX ( [Target to Date] - [Revenue], 0 )\n)", needed, rec)),
       wrong_dax("Unknown has no target but is told to stay on plan", "Unknown không có chỉ tiêu nhưng lại được khuyên giữ kế hoạch",
                 dax(REVENUE, TARGET, LY, lost_rev, gap, needed, rec.replace('        ISBLANK ( [Target to Date] ), "Assign a region",\n', ""))),
       wrong_dax("the Total row gets a recommendation of its own", "Dòng Total cũng có khuyến nghị riêng",
                 dax(REVENUE, TARGET, LY, lost_rev, gap, needed, rec.replace("IF (\n    HASONEVALUE ( dim_customer[region] ),\n    SWITCH", "SWITCH", 1).rsplit("\n)", 1)[0]))],
      extra=["fact_target"], extra_rels=[TARGET_REL])
    return P
