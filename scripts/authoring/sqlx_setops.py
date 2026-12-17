# scripts/authoring/sqlx_setops.py
"""Intermediate SQL, topic "Set Operations & Advanced GROUP BY": sql-411 … sql-418.
Fictional company: TechZone, an electronics retailer selling online and in stores (all data invented)."""

from __future__ import annotations

from datetime import timedelta

from sql_authoring import S, W, sql
from sqlx_common import d, iso, pick, ri, size

TOPIC = "sql-set-ops-grouping"

CTX_EN = ("You are a Data Analyst at TechZone, a fictional electronics retailer. Every sale, online or in a store, is a row of "
          "`sales`; a returned sale keeps its row with `returned = true`.")
CTX_VI = ("Bạn là Data Analyst tại TechZone, một chuỗi bán lẻ điện tử giả lập. Mỗi giao dịch, online hay tại cửa hàng, là một dòng "
          "trong bảng `sales`; giao dịch bị trả hàng vẫn giữ dòng với `returned = true`.")

SALES = [("sale_id", "INTEGER", "sale id", "mã giao dịch"),
         ("sale_date", "DATE", "date of the sale", "ngày bán"),
         ("customer_id", "INTEGER", "customer", "khách hàng"),
         ("region", "TEXT", "'North', 'Central' or 'South'", "'North', 'Central' hoặc 'South'"),
         ("channel", "TEXT", "'online' or 'store'", "'online' hoặc 'store'"),
         ("category", "TEXT", "product category", "danh mục sản phẩm"),
         ("amount", "INTEGER", "sale value (VND)", "giá trị giao dịch (VND)"),
         ("returned", "BOOLEAN", "true when the goods were returned", "true khi hàng bị trả lại")]

CATS = ["Laptops", "Phones", "Audio", "Accessories"]


def _sales(rng, t, start="2025-11-01", days=150, n=(18, 24), big=(150, 260), cats=CATS, regions=("North", "Central", "South"),
           customers=(8, 10), customers_big=(40, 70)):
    nc = size(t, customers, customers_big, rng)
    rows = []
    for k in range(1, size(t, n, big, rng) + 1):
        rows.append((k, iso(d(start) + timedelta(days=ri(rng, 0, days - 1))), ri(rng, 1, nc), pick(rng, list(regions)),
                     pick(rng, ["online", "store"]), pick(rng, cats), ri(rng, 2, 80) * 250000, bool(rng.random() < 0.12)))
    rows.sort(key=lambda r: (r[1], r[0]))
    return [(i,) + r[1:] for i, r in enumerate(rows, 1)]


def _m(rng, t):
    return {"sales": _sales(rng, t)}


# ---------------------------------------------------------------- 411 INTERSECT

P411 = S(
    "411", "customers-in-both-channels", "Customers in Both Channels", "Khách mua ở cả hai kênh", "easy",
    CTX_EN + " The loyalty team wants the omnichannel customers.", CTX_VI + " Đội loyalty cần danh sách khách đa kênh.",
    {"sales": SALES}, _m,
    ["Return each customer who has **at least one online sale and at least one store sale** (returned sales count too), once."],
    ["Trả về mỗi khách có **ít nhất một giao dịch online và ít nhất một giao dịch tại cửa hàng** (tính cả giao dịch bị trả), mỗi khách một dòng."],
    [("customer_id", "customer id", "mã khách")],
    sql("""
        SELECT customer_id FROM sales WHERE channel = 'online'
        INTERSECT
        SELECT customer_id FROM sales WHERE channel = 'store'
        ORDER BY customer_id;
    """),
    [W("union", "UNION returns customers of either channel", "UNION trả về khách của một trong hai kênh",
       sql("SELECT customer_id FROM sales WHERE channel = 'online' UNION SELECT customer_id FROM sales WHERE channel = 'store' ORDER BY customer_id;")),
     W("intersect_all", "INTERSECT ALL keeps a customer several times", "INTERSECT ALL giữ một khách nhiều lần",
       sql("SELECT customer_id FROM sales WHERE channel = 'online' INTERSECT ALL SELECT customer_id FROM sales WHERE channel = 'store' ORDER BY customer_id;")),
     W("online_only", "returns every online customer", "trả về mọi khách online",
       sql("SELECT DISTINCT customer_id FROM sales WHERE channel = 'online' ORDER BY customer_id;"))],
    ["Build the set of online customers and the set of store customers.", "`INTERSECT` keeps the values present in both and removes duplicates.",
     "One ORDER BY at the end sorts the combined result."],
    ["Tạo tập khách online và tập khách tại cửa hàng.", "`INTERSECT` giữ giá trị có ở cả hai và bỏ trùng.",
     "Một ORDER BY ở cuối sắp xếp kết quả đã ghép."],
    "How many customers are omnichannel, and do they spend more than single-channel customers?",
    "Có bao nhiêu khách đa kênh, và họ có chi tiêu nhiều hơn khách một kênh không?",
    tags=["intersect", "set-operations"], sort_en="By `customer_id` ascending.", sort_vi="Theo `customer_id` tăng dần.",
)

# ---------------------------------------------------------------- 412 EXCEPT


def _m412(rng, t):
    return {"sales": _sales(rng, t, start="2025-10-01", days=150)}


P412 = S(
    "412", "lapsed-customers-with-except", "Lapsed Customers with EXCEPT", "Khách rời bỏ với EXCEPT", "easy",
    CTX_EN + " A customer who bought in 2025 but has not bought anything in 2026 is called **lapsed**.",
    CTX_VI + " Khách mua trong năm 2025 nhưng chưa mua gì trong năm 2026 gọi là khách **rời bỏ** (lapsed).",
    {"sales": SALES}, _m412,
    ["Only sales that were **not returned** count as buying.",
     "Return the customers with a non-returned sale in 2025 and **no** non-returned sale in 2026, once each."],
    ["Chỉ giao dịch **không bị trả hàng** mới được tính là mua.",
     "Trả về các khách có giao dịch không bị trả trong năm 2025 và **không có** giao dịch không bị trả nào trong 2026, mỗi khách một dòng."],
    [("customer_id", "customer id", "mã khách")],
    sql("""
        SELECT customer_id FROM sales WHERE NOT returned AND sale_date <  DATE '2026-01-01'
        EXCEPT
        SELECT customer_id FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01'
        ORDER BY customer_id;
    """),
    [W("reversed", "subtracts in the wrong direction (new customers of 2026)", "trừ ngược chiều (ra khách mới của 2026)",
       sql("""
           SELECT customer_id FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01'
           EXCEPT SELECT customer_id FROM sales WHERE NOT returned AND sale_date < DATE '2026-01-01' ORDER BY customer_id;
       """)),
     W("returns_count", "counts returned sales as buying", "tính cả giao dịch bị trả là có mua",
       sql("""
           SELECT customer_id FROM sales WHERE sale_date < DATE '2026-01-01'
           EXCEPT SELECT customer_id FROM sales WHERE sale_date >= DATE '2026-01-01' ORDER BY customer_id;
       """)),
     W("except_all", "EXCEPT ALL subtracts sale by sale and keeps duplicates", "EXCEPT ALL trừ từng giao dịch và giữ dòng trùng",
       sql("""
           SELECT customer_id FROM sales WHERE NOT returned AND sale_date < DATE '2026-01-01'
           EXCEPT ALL SELECT customer_id FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01' ORDER BY customer_id;
       """))],
    ["`A EXCEPT B` keeps the rows of A that are not in B, without duplicates. Order matters: A EXCEPT B ≠ B EXCEPT A.",
     "Apply the same filter (not returned) to both sides."],
    ["`A EXCEPT B` giữ các dòng của A không có trong B, không trùng lặp. Thứ tự quan trọng: A EXCEPT B ≠ B EXCEPT A.",
     "Áp cùng điều kiện (không bị trả) cho cả hai vế."],
    "How many 2025 customers have not come back yet, and is a win-back offer worth it?",
    "Bao nhiêu khách năm 2025 chưa quay lại, và có đáng gửi ưu đãi kéo họ về?",
    tags=["except", "set-operations"], sort_en="By `customer_id` ascending.", sort_vi="Theo `customer_id` tăng dần.",
)

# ---------------------------------------------------------------- 413 ROLLUP with labels

P413 = S(
    "413", "region-category-rollup", "Region × Category with ROLLUP", "Vùng × danh mục với ROLLUP", "medium",
    CTX_EN, CTX_VI, {"sales": SALES}, _m,
    ["Only sales that were **not returned**.",
     "Revenue (sum of amount) per region and category, plus **one subtotal per region** and **one grand total**.",
     "Subtotal rows show `category = 'All categories'`; the grand total shows `region = 'All regions'` and `category = 'All categories'`. "
     "Use `GROUPING()` to tell a subtotal row from real data."],
    ["Chỉ giao dịch **không bị trả hàng**.",
     "Doanh thu (tổng amount) theo vùng và danh mục, cộng thêm **một dòng tổng phụ cho mỗi vùng** và **một dòng tổng chung**.",
     "Dòng tổng phụ ghi `category = 'All categories'`; dòng tổng chung ghi `region = 'All regions'` và `category = 'All categories'`. "
     "Dùng `GROUPING()` để phân biệt dòng tổng với dữ liệu thật."],
    [("region", "region or 'All regions'", "vùng hoặc 'All regions'"), ("category", "category or 'All categories'", "danh mục hoặc 'All categories'"),
     ("revenue", "sum of amount", "tổng amount")],
    sql("""
        SELECT
            CASE WHEN GROUPING(region) = 1   THEN 'All regions'    ELSE region   END AS region,
            CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category,
            SUM(amount) AS revenue
        FROM sales
        WHERE NOT returned
        GROUP BY ROLLUP (region, category)
        ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
    """),
    [W("no_rollup", "plain GROUP BY: no subtotal and no total rows", "GROUP BY thường: không có dòng tổng phụ và tổng chung",
       sql("""
           SELECT region, category, SUM(amount) AS revenue FROM sales WHERE NOT returned
           GROUP BY region, category ORDER BY region, category;
       """)),
     W("cube", "CUBE adds per-category totals across regions too", "CUBE thêm cả tổng theo danh mục trên mọi vùng",
       sql("""
           SELECT CASE WHEN GROUPING(region) = 1 THEN 'All regions' ELSE region END AS region,
                  CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category, SUM(amount) AS revenue
           FROM sales WHERE NOT returned GROUP BY CUBE (region, category)
           ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
       """)),
     W("rollup_reversed", "ROLLUP (category, region) gives subtotals per category instead of per region",
       "ROLLUP (category, region) cho tổng phụ theo danh mục thay vì theo vùng",
       sql("""
           SELECT CASE WHEN GROUPING(region) = 1 THEN 'All regions' ELSE region END AS region,
                  CASE WHEN GROUPING(category) = 1 THEN 'All categories' ELSE category END AS category, SUM(amount) AS revenue
           FROM sales WHERE NOT returned GROUP BY ROLLUP (category, region)
           ORDER BY GROUPING(region), sales.region, GROUPING(category), sales.category;
       """))],
    ["`ROLLUP (region, category)` = the groups (region, category), (region) and ().",
     "On subtotal rows the rolled-up column is NULL; `GROUPING(col) = 1` says so, then CASE writes the label.",
     "Sort with GROUPING() so each subtotal follows its region and the total comes last."],
    ["`ROLLUP (region, category)` = các nhóm (region, category), (region) và ().",
     "Ở dòng tổng, cột bị gộp là NULL; `GROUPING(cột) = 1` báo điều đó, rồi CASE ghi nhãn.",
     "Sắp xếp bằng GROUPING() để mỗi tổng phụ nằm sau vùng của nó và tổng chung ở cuối."],
    "Which region drives the total, and inside it which category?",
    "Vùng nào kéo tổng doanh thu, và trong vùng đó danh mục nào?",
    tags=["rollup", "grouping", "group-by"],
    sort_en="Regions A→Z with their categories A→Z and the region subtotal last; the grand total at the very end "
            "(`ORDER BY GROUPING(region), region, GROUPING(category), category`).",
    sort_vi="Vùng A→Z, trong mỗi vùng danh mục A→Z và tổng phụ của vùng ở cuối; dòng tổng chung ở cuối cùng "
            "(`ORDER BY GROUPING(region), region, GROUPING(category), category`).",
)

# ---------------------------------------------------------------- 414 GROUPING SETS levels

P414 = S(
    "414", "revenue-by-grouping-sets", "One Query, Three Breakdowns", "Một query, ba cách chia", "medium",
    CTX_EN + " The dashboard needs revenue by channel, by region and the total, from a single query.",
    CTX_VI + " Dashboard cần doanh thu theo kênh, theo vùng và tổng, từ một query duy nhất.",
    {"sales": SALES}, _m,
    ["Only sales that were **not returned**.",
     "Use `GROUPING SETS ((channel), (region), ())`.",
     "`breakdown`: `'channel'`, `'region'` or `'total'`; `value`: the channel or region name, or `'All'` on the total row.",
     "`revenue`: sum of amount; `sales`: number of sales."],
    ["Chỉ giao dịch **không bị trả hàng**.",
     "Dùng `GROUPING SETS ((channel), (region), ())`.",
     "`breakdown`: `'channel'`, `'region'` hoặc `'total'`; `value`: tên kênh hoặc vùng, hoặc `'All'` ở dòng tổng.",
     "`revenue`: tổng amount; `sales`: số giao dịch."],
    [("breakdown", "channel / region / total", "channel / region / total"), ("value", "channel or region name, or 'All'", "tên kênh hoặc vùng, hoặc 'All'"),
     ("revenue", "sum of amount", "tổng amount"), ("sales", "number of sales", "số giao dịch")],
    sql("""
        SELECT
            CASE WHEN GROUPING(channel) = 0 THEN 'channel'
                 WHEN GROUPING(region) = 0  THEN 'region'
                 ELSE 'total' END                     AS breakdown,
            COALESCE(channel, region, 'All')          AS value,
            SUM(amount)                               AS revenue,
            COUNT(*)                                  AS sales
        FROM sales
        WHERE NOT returned
        GROUP BY GROUPING SETS ((channel), (region), ())
        ORDER BY 1, 2;
    """),
    [W("rollup", "ROLLUP (channel, region) builds channel × region rows instead of a region breakdown",
       "ROLLUP (channel, region) tạo dòng kênh × vùng thay vì cách chia theo vùng",
       sql("""
           SELECT CASE WHEN GROUPING(channel) = 0 AND GROUPING(region) = 1 THEN 'channel'
                       WHEN GROUPING(region) = 0 THEN 'region' ELSE 'total' END AS breakdown,
                  COALESCE(region, channel, 'All') AS value, SUM(amount) AS revenue, COUNT(*) AS sales
           FROM sales WHERE NOT returned GROUP BY ROLLUP (channel, region) ORDER BY 1, 2;
       """)),
     W("no_total", "forgets the empty grouping set ()", "quên grouping set rỗng ()",
       sql("""
           SELECT CASE WHEN GROUPING(channel) = 0 THEN 'channel' ELSE 'region' END AS breakdown,
                  COALESCE(channel, region) AS value, SUM(amount) AS revenue, COUNT(*) AS sales
           FROM sales WHERE NOT returned GROUP BY GROUPING SETS ((channel), (region)) ORDER BY 1, 2;
       """)),
     W("returns_kept", "keeps returned sales", "giữ cả giao dịch bị trả",
       sql("""
           SELECT CASE WHEN GROUPING(channel) = 0 THEN 'channel' WHEN GROUPING(region) = 0 THEN 'region' ELSE 'total' END AS breakdown,
                  COALESCE(channel, region, 'All') AS value, SUM(amount) AS revenue, COUNT(*) AS sales
           FROM sales GROUP BY GROUPING SETS ((channel), (region), ()) ORDER BY 1, 2;
       """))],
    ["Each grouping set is an independent GROUP BY; the results are stacked like a UNION ALL.",
     "`GROUPING(col) = 0` means the row is grouped by that column.", "`COALESCE(channel, region, 'All')` picks the one that is filled."],
    ["Mỗi grouping set là một GROUP BY độc lập; kết quả được xếp chồng như UNION ALL.",
     "`GROUPING(cột) = 0` nghĩa là dòng được gom theo cột đó.", "`COALESCE(channel, region, 'All')` chọn cột đang có giá trị."],
    "Is the online share the same as the share of the biggest region, or do they tell different stories?",
    "Tỉ trọng online và tỉ trọng của vùng lớn nhất có cùng câu chuyện không?",
    tags=["grouping-sets", "grouping", "group-by"], sort_en="By `breakdown`, then `value` ascending.", sort_vi="Theo `breakdown`, rồi `value` tăng dần.",
)

# ---------------------------------------------------------------- 415 FILTER

P415 = S(
    "415", "region-scorecard-with-filter", "Region Scorecard with FILTER", "Bảng điểm vùng với FILTER", "medium",
    CTX_EN, CTX_VI, {"sales": SALES}, _m,
    ["Per region, in one pass over `sales`:",
     "`net_revenue`: sum of amount of sales **not returned**;",
     "`online_revenue`: sum of amount of online sales not returned (0 when none);",
     "`online_share`: online_revenue / net_revenue × 100, rounded to 1 decimal;",
     "`return_rate`: returned sales / all sales × 100 (counts, not amounts), rounded to 1 decimal."],
    ["Theo vùng, trong một lần duyệt bảng `sales`:",
     "`net_revenue`: tổng amount của giao dịch **không bị trả**;",
     "`online_revenue`: tổng amount của giao dịch online không bị trả (0 nếu không có);",
     "`online_share`: online_revenue / net_revenue × 100, làm tròn 1 chữ số;",
     "`return_rate`: số giao dịch bị trả / tổng số giao dịch × 100 (theo số lượng, không theo tiền), làm tròn 1 chữ số."],
    [("region", "region", "vùng"), ("net_revenue", "revenue not returned", "doanh thu không bị trả"),
     ("online_revenue", "online revenue not returned", "doanh thu online không bị trả"), ("online_share", "% online, 1 decimal", "% online, 1 chữ số"),
     ("return_rate", "% of sales returned, 1 decimal", "% giao dịch bị trả, 1 chữ số")],
    sql("""
        SELECT
            region,
            SUM(amount) FILTER (WHERE NOT returned)                                     AS net_revenue,
            COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) AS online_revenue,
            ROUND(COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) * 100.0
                  / SUM(amount) FILTER (WHERE NOT returned), 1)                         AS online_share,
            ROUND(COUNT(*) FILTER (WHERE returned) * 100.0 / COUNT(*), 1)               AS return_rate
        FROM sales
        GROUP BY region
        ORDER BY region;
    """),
    [W("returns_in_online", "online revenue includes returned online sales", "doanh thu online tính cả giao dịch online bị trả",
       sql("""
           SELECT region, SUM(amount) FILTER (WHERE NOT returned) AS net_revenue,
                  COALESCE(SUM(amount) FILTER (WHERE channel = 'online'), 0) AS online_revenue,
                  ROUND(COALESCE(SUM(amount) FILTER (WHERE channel = 'online'), 0) * 100.0 / SUM(amount) FILTER (WHERE NOT returned), 1) AS online_share,
                  ROUND(COUNT(*) FILTER (WHERE returned) * 100.0 / COUNT(*), 1) AS return_rate
           FROM sales GROUP BY region ORDER BY region;
       """)),
     W("return_rate_amount", "return_rate is computed on amounts instead of counts", "return_rate tính theo tiền thay vì theo số giao dịch",
       sql("""
           SELECT region, SUM(amount) FILTER (WHERE NOT returned) AS net_revenue,
                  COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) AS online_revenue,
                  ROUND(COALESCE(SUM(amount) FILTER (WHERE NOT returned AND channel = 'online'), 0) * 100.0 / SUM(amount) FILTER (WHERE NOT returned), 1) AS online_share,
                  ROUND(SUM(amount) FILTER (WHERE returned) * 100.0 / SUM(amount), 1) AS return_rate
           FROM sales GROUP BY region ORDER BY region;
       """)),
     W("where_not_returned", "filters returned sales in WHERE, so the return rate is always 0", "lọc giao dịch bị trả ở WHERE nên tỉ lệ trả luôn bằng 0",
       sql("""
           SELECT region, SUM(amount) AS net_revenue, COALESCE(SUM(amount) FILTER (WHERE channel = 'online'), 0) AS online_revenue,
                  ROUND(COALESCE(SUM(amount) FILTER (WHERE channel = 'online'), 0) * 100.0 / SUM(amount), 1) AS online_share,
                  ROUND(COUNT(*) FILTER (WHERE returned) * 100.0 / COUNT(*), 1) AS return_rate
           FROM sales WHERE NOT returned GROUP BY region ORDER BY region;
       """))],
    ["`agg(...) FILTER (WHERE cond)` aggregates only the rows that meet the condition, inside the same GROUP BY.",
     "Keep every row in FROM (no WHERE): the return rate needs the returned sales.",
     "A FILTER that matches no row returns NULL for SUM: COALESCE it to 0."],
    ["`agg(...) FILTER (WHERE điều_kiện)` chỉ tổng hợp các dòng thỏa điều kiện, trong cùng một GROUP BY.",
     "Giữ mọi dòng (không dùng WHERE): tỉ lệ trả hàng cần các giao dịch bị trả.",
     "FILTER không khớp dòng nào thì SUM trả NULL: dùng COALESCE về 0."],
    "Is a high online share linked to a high return rate?",
    "Vùng có tỉ trọng online cao có đi kèm tỉ lệ trả hàng cao không?",
    tags=["filter", "conditional-aggregation", "group-by"], sort_en="By `region` ascending.", sort_vi="Theo `region` tăng dần.",
)

# ---------------------------------------------------------------- 416 pivot by month


def _m416(rng, t):
    rows = _sales(rng, t, start="2026-01-01", days=90, cats=CATS + ["Wearables"])
    if t != "hidden_1":  # one category without any sale in March
        rows = [r for r in rows if not (r[5] == "Wearables" and r[1] >= "2026-03-01")]
    return {"sales": rows}


P416 = S(
    "416", "category-month-pivot", "Category × Month Pivot", "Pivot danh mục × tháng", "medium",
    CTX_EN + " Finance wants the first quarter of 2026 as a pivot table: one row per category, one column per month.",
    CTX_VI + " Tài chính cần quý 1/2026 dạng bảng pivot: mỗi danh mục một dòng, mỗi tháng một cột.",
    {"sales": SALES}, _m416,
    ["Only sales **not returned**, dated in January-March 2026.",
     "Columns `jan`, `feb`, `mar`: revenue of the category in that month, **0** (not NULL) when it sold nothing that month.",
     "`q1_total`: the three months together."],
    ["Chỉ giao dịch **không bị trả**, trong tháng 1-3/2026.",
     "Các cột `jan`, `feb`, `mar`: doanh thu của danh mục trong tháng đó, bằng **0** (không phải NULL) khi tháng đó không bán được.",
     "`q1_total`: tổng ba tháng."],
    [("category", "category", "danh mục"), ("jan", "January revenue", "doanh thu tháng 1"), ("feb", "February revenue", "doanh thu tháng 2"),
     ("mar", "March revenue", "doanh thu tháng 3"), ("q1_total", "January-March revenue", "doanh thu tháng 1-3")],
    sql("""
        SELECT
            category,
            COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1), 0) AS jan,
            COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2), 0) AS feb,
            COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3), 0) AS mar,
            SUM(amount)                                                               AS q1_total
        FROM sales
        WHERE NOT returned
          AND sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
        GROUP BY category
        ORDER BY category;
    """),
    [W("null_months", "leaves NULL for a month without sales", "để NULL cho tháng không có doanh số",
       sql("""
           SELECT category, SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1) AS jan,
                  SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2) AS feb,
                  SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3) AS mar, SUM(amount) AS q1_total
           FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
           GROUP BY category ORDER BY category;
       """)),
     W("counts", "counts sales instead of summing the amount", "đếm số giao dịch thay vì cộng amount",
       sql("""
           SELECT category, COUNT(*) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1) AS jan,
                  COUNT(*) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2) AS feb,
                  COUNT(*) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3) AS mar, COUNT(*) AS q1_total
           FROM sales WHERE NOT returned AND sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
           GROUP BY category ORDER BY category;
       """)),
     W("returns_in", "keeps returned sales", "giữ giao dịch bị trả",
       sql("""
           SELECT category, COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 1), 0) AS jan,
                  COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 2), 0) AS feb,
                  COALESCE(SUM(amount) FILTER (WHERE EXTRACT(MONTH FROM sale_date) = 3), 0) AS mar, SUM(amount) AS q1_total
           FROM sales WHERE sale_date >= DATE '2026-01-01' AND sale_date < DATE '2026-04-01'
           GROUP BY category ORDER BY category;
       """))],
    ["A pivot in SQL = one aggregate per output column, each with its own FILTER (or a `SUM(CASE WHEN … THEN amount END)`).",
     "Wrap each column in COALESCE(…, 0) because an empty FILTER returns NULL."],
    ["Pivot trong SQL = mỗi cột kết quả là một hàm tổng hợp với FILTER riêng (hoặc `SUM(CASE WHEN … THEN amount END)`).",
     "Bọc mỗi cột bằng COALESCE(…, 0) vì FILTER rỗng trả về NULL."],
    "Which category is accelerating through the quarter, and which one stalled in March?",
    "Danh mục nào tăng tốc qua từng tháng, danh mục nào chững lại trong tháng 3?",
    tags=["pivot", "filter", "conditional-aggregation"], sort_en="By `category` ascending.", sort_vi="Theo `category` tăng dần.",
)

# ---------------------------------------------------------------- 417 single-channel customers


def _m417(rng, t):
    return {"sales": _sales(rng, t, customers=(9, 11))}


P417 = S(
    "417", "single-channel-customers", "Single-Channel Customers", "Khách chỉ mua một kênh", "medium",
    CTX_EN + " Marketing targets customers who use only one channel, with a different message per channel.",
    CTX_VI + " Marketing nhắm tới khách chỉ dùng một kênh, mỗi kênh một thông điệp khác nhau.",
    {"sales": SALES}, _m417,
    ["All sales count (returned ones too).",
     "Return the customers who bought **only online** with `only_channel = 'online'` and those who bought **only in stores** "
     "with `only_channel = 'store'`. Customers who used both channels do not appear."],
    ["Tính mọi giao dịch (kể cả bị trả).",
     "Trả về khách **chỉ mua online** với `only_channel = 'online'` và khách **chỉ mua tại cửa hàng** với `only_channel = 'store'`. "
     "Khách dùng cả hai kênh thì không hiện."],
    [("customer_id", "customer id", "mã khách"), ("only_channel", "'online' or 'store'", "'online' hoặc 'store'")],
    sql("""
        (SELECT customer_id, 'online' AS only_channel FROM sales WHERE channel = 'online'
         EXCEPT
         SELECT customer_id, 'online' FROM sales WHERE channel = 'store')
        UNION ALL
        (SELECT customer_id, 'store' FROM sales WHERE channel = 'store'
         EXCEPT
         SELECT customer_id, 'store' FROM sales WHERE channel = 'online')
        ORDER BY customer_id;
    """),
    [W("online_side_only", "returns only the online-only customers", "chỉ trả về khách chỉ mua online",
       sql("""
           SELECT customer_id, 'online' AS only_channel FROM sales WHERE channel = 'online'
           EXCEPT SELECT customer_id, 'online' FROM sales WHERE channel = 'store' ORDER BY customer_id;
       """)),
     W("label_mismatch", "the second EXCEPT compares ('store') rows with ('online') rows, so nothing is removed",
       "EXCEPT thứ hai so dòng ('store') với dòng ('online') nên không loại được ai",
       sql("""
           (SELECT customer_id, 'online' AS only_channel FROM sales WHERE channel = 'online'
            EXCEPT SELECT customer_id, 'online' FROM sales WHERE channel = 'store')
           UNION ALL
           (SELECT customer_id, 'store' FROM sales WHERE channel = 'store'
            EXCEPT SELECT customer_id, 'online' FROM sales WHERE channel = 'online')
           ORDER BY customer_id;
       """)),
     W("distinct_channel", "lists every customer-channel pair, including customers of both channels",
       "liệt kê mọi cặp khách-kênh, kể cả khách dùng cả hai kênh",
       sql("SELECT DISTINCT customer_id, channel AS only_channel FROM sales ORDER BY customer_id, only_channel;"))],
    ["Online-only = online customers EXCEPT store customers; store-only is the mirror.",
     "Stack the two results with UNION ALL (they cannot overlap).",
     "EXCEPT compares whole rows: the constant label must be the same on both sides of each EXCEPT. Parentheses make the order explicit."],
    ["Chỉ online = khách online EXCEPT khách cửa hàng; chỉ cửa hàng là chiều ngược lại.",
     "Xếp chồng hai kết quả bằng UNION ALL (hai phần không thể trùng).",
     "EXCEPT so sánh cả dòng: nhãn hằng số phải giống nhau ở hai vế của mỗi EXCEPT. Dấu ngoặc làm rõ thứ tự thực hiện."],
    "Are single-channel customers mostly online or in stores, and what would make them try the other channel?",
    "Khách một kênh chủ yếu mua online hay tại cửa hàng, và điều gì khiến họ thử kênh còn lại?",
    tags=["except", "union-all", "set-operations"], sort_en="By `customer_id` ascending.", sort_vi="Theo `customer_id` tăng dần.",
)

# ---------------------------------------------------------------- 418 year / quarter report


def _m418(rng, t):
    return {"sales": _sales(rng, t, start="2025-04-01", days=330)}


P418 = S(
    "418", "year-quarter-report", "Year and Quarter Report", "Báo cáo theo năm và quý", "hard",
    CTX_EN + " The board report shows revenue per quarter, a subtotal per year and the total of the whole period.",
    CTX_VI + " Báo cáo hội đồng quản trị cho doanh thu theo quý, tổng phụ theo năm và tổng của cả giai đoạn.",
    {"sales": SALES}, _m418,
    ["Only sales **not returned**.",
     "`period`: `'2025-Q3'` style for quarter rows, `'2025 total'` for year rows and `'Grand total'` for the last row.",
     "`revenue`: sum of amount; `share_pct`: revenue / revenue of the whole period × 100, rounded to 1 decimal.",
     "Use `ROLLUP (year, quarter)` where year and quarter come from `EXTRACT`."],
    ["Chỉ giao dịch **không bị trả**.",
     "`period`: dạng `'2025-Q3'` cho dòng quý, `'2025 total'` cho dòng năm và `'Grand total'` cho dòng cuối.",
     "`revenue`: tổng amount; `share_pct`: revenue / doanh thu cả giai đoạn × 100, làm tròn 1 chữ số.",
     "Dùng `ROLLUP (year, quarter)` với year và quarter lấy từ `EXTRACT`."],
    [("period", "YYYY-Qn / YYYY total / Grand total", "YYYY-Qn / YYYY total / Grand total"), ("revenue", "sum of amount", "tổng amount"),
     ("share_pct", "% of the whole period, 1 decimal", "% của cả giai đoạn, 1 chữ số")],
    sql("""
        WITH s AS (
            SELECT EXTRACT(YEAR FROM sale_date)::int AS yr, EXTRACT(QUARTER FROM sale_date)::int AS qtr, amount
            FROM sales
            WHERE NOT returned
        ), r AS (
            SELECT yr, qtr, GROUPING(yr) AS g_yr, GROUPING(qtr) AS g_qtr, SUM(amount) AS revenue
            FROM s
            GROUP BY ROLLUP (yr, qtr)
        )
        SELECT
            CASE WHEN g_yr = 1  THEN 'Grand total'
                 WHEN g_qtr = 1 THEN yr || ' total'
                 ELSE yr || '-Q' || qtr END                                  AS period,
            revenue,
            ROUND(revenue * 100.0 / (SELECT SUM(amount) FROM s), 1)          AS share_pct
        FROM r
        ORDER BY g_yr, yr, g_qtr, qtr;
    """),
    [W("share_of_year", "share is computed against the year instead of the whole period", "tỉ trọng tính trên năm thay vì cả giai đoạn",
       sql("""
           WITH s AS (SELECT EXTRACT(YEAR FROM sale_date)::int AS yr, EXTRACT(QUARTER FROM sale_date)::int AS qtr, amount FROM sales WHERE NOT returned),
                r AS (SELECT yr, qtr, GROUPING(yr) AS g_yr, GROUPING(qtr) AS g_qtr, SUM(amount) AS revenue FROM s GROUP BY ROLLUP (yr, qtr))
           SELECT CASE WHEN g_yr = 1 THEN 'Grand total' WHEN g_qtr = 1 THEN yr || ' total' ELSE yr || '-Q' || qtr END AS period, revenue,
                  ROUND(revenue * 100.0 / COALESCE((SELECT SUM(amount) FROM s x WHERE x.yr = r.yr), (SELECT SUM(amount) FROM s)), 1) AS share_pct
           FROM r ORDER BY g_yr, yr, g_qtr, qtr;
       """)),
     W("quarter_only", "groups by quarter without the year: Q2 of two years merge", "gom theo quý mà không có năm: Q2 của hai năm bị gộp",
       sql("""
           WITH s AS (SELECT EXTRACT(YEAR FROM sale_date)::int AS yr, EXTRACT(QUARTER FROM sale_date)::int AS qtr, amount FROM sales WHERE NOT returned),
                r AS (SELECT qtr, GROUPING(qtr) AS g_qtr, SUM(amount) AS revenue FROM s GROUP BY ROLLUP (qtr))
           SELECT CASE WHEN g_qtr = 1 THEN 'Grand total' ELSE 'Q' || qtr END AS period, revenue,
                  ROUND(revenue * 100.0 / (SELECT SUM(amount) FROM s), 1) AS share_pct
           FROM r ORDER BY g_qtr, qtr;
       """)),
     W("returns_in", "keeps returned sales", "giữ giao dịch bị trả",
       sql("""
           WITH s AS (SELECT EXTRACT(YEAR FROM sale_date)::int AS yr, EXTRACT(QUARTER FROM sale_date)::int AS qtr, amount FROM sales),
                r AS (SELECT yr, qtr, GROUPING(yr) AS g_yr, GROUPING(qtr) AS g_qtr, SUM(amount) AS revenue FROM s GROUP BY ROLLUP (yr, qtr))
           SELECT CASE WHEN g_yr = 1 THEN 'Grand total' WHEN g_qtr = 1 THEN yr || ' total' ELSE yr || '-Q' || qtr END AS period, revenue,
                  ROUND(revenue * 100.0 / (SELECT SUM(amount) FROM s), 1) AS share_pct
           FROM r ORDER BY g_yr, yr, g_qtr, qtr;
       """))],
    ["Extract year and quarter in a CTE, then `GROUP BY ROLLUP (yr, qtr)`: quarter rows, one row per year, one grand total.",
     "Keep `GROUPING()` as columns to build the label and to sort (quarters, then the year subtotal, grand total last).",
     "Divide by the grand total from a scalar subquery."],
    ["Lấy năm và quý trong một CTE, rồi `GROUP BY ROLLUP (yr, qtr)`: dòng quý, mỗi năm một dòng, một dòng tổng chung.",
     "Giữ `GROUPING()` thành cột để ghép nhãn và sắp xếp (các quý, rồi tổng phụ năm, tổng chung cuối cùng).",
     "Chia cho tổng chung lấy từ scalar subquery."],
    "Which quarter carries the period, and does the newer year already outpace the older one?",
    "Quý nào gánh cả giai đoạn, và năm mới đã vượt năm cũ chưa?",
    tags=["rollup", "grouping", "scalar-subquery"],
    sort_en="By year, the quarters of the year then its total; the grand total last (`ORDER BY g_yr, yr, g_qtr, qtr`).",
    sort_vi="Theo năm, các quý của năm rồi dòng tổng năm; dòng tổng chung cuối cùng (`ORDER BY g_yr, yr, g_qtr, qtr`).",
)

PROBLEMS = [P411, P412, P413, P414, P415, P416, P417, P418]
