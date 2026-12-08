-- 2(a) INNER JOIN, category totals, HAVING threshold
SELECT s.category,
       SUM(w.units_sold) AS total_units,
       SUM(w.stockout_days) AS total_stockout_days
FROM weekly_sales w
INNER JOIN skus s ON s.sku_id = w.sku_id
GROUP BY s.category
HAVING SUM(w.units_sold) > 300000
ORDER BY total_units DESC;

-- 2(b) LEFT JOIN: count joined weekly_sales rows, including no-history SKU
SELECT s.sku_id, s.sku_name, COUNT(w.week_no) AS sku_weeks
FROM skus s
LEFT JOIN weekly_sales w ON w.sku_id = s.sku_id
GROUP BY s.sku_id, s.sku_name
ORDER BY sku_weeks ASC, s.sku_id;

-- 2(c) stock-out incidence by season, using two CTEs and a JOIN
WITH total_by_season AS (
    SELECT c.season, COUNT(*) AS total_sku_weeks
    FROM weekly_sales w
    JOIN calendar_weeks c ON c.week_no = w.week_no
    GROUP BY c.season
),
affected_by_season AS (
    SELECT c.season, COUNT(*) AS affected_sku_weeks
    FROM weekly_sales w
    JOIN calendar_weeks c ON c.week_no = w.week_no
    WHERE w.stockout_days > 0
    GROUP BY c.season
)
SELECT t.season, t.total_sku_weeks, a.affected_sku_weeks,
       ROUND(a.affected_sku_weeks * 100.0 / t.total_sku_weeks, 2) AS incidence_pct
FROM total_by_season t
JOIN affected_by_season a ON a.season = t.season
ORDER BY t.season;
