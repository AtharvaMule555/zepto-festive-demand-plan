-- 6(a) Clean-week plan table. Export the result unedited as sku_plan.csv.
WITH pre_festive AS (
    SELECT sku_id, AVG(units_sold) AS pre_festive_avg
    FROM weekly_sales
    WHERE week_no BETWEEN 25 AND 36 AND stockout_days = 0
    GROUP BY sku_id
),
festive AS (
    SELECT sku_id, AVG(units_sold) AS festive_avg
    FROM weekly_sales
    WHERE week_no BETWEEN 37 AND 40 AND stockout_days = 0
    GROUP BY sku_id
),
sku_uplift AS (
    SELECT p.sku_id, f.festive_avg / p.pre_festive_avg AS sku_uplift
    FROM pre_festive p
    JOIN festive f ON f.sku_id = p.sku_id
),
category_uplift_cte AS (
    SELECT s.category, AVG(u.sku_uplift) AS category_uplift
    FROM sku_uplift u
    JOIN skus s ON s.sku_id = u.sku_id
    GROUP BY s.category
),
current_baseline AS (
    SELECT sku_id,
           COUNT(*) AS clean_weeks,
           AVG(units_sold) AS baseline_units
    FROM weekly_sales
    WHERE week_no BETWEEN 77 AND 88 AND stockout_days = 0
    GROUP BY sku_id
)
SELECT s.sku_id, s.sku_name, s.category,
       b.clean_weeks,
       ROUND(b.baseline_units, 2) AS baseline_units,
       ROUND(c.category_uplift, 4) AS category_uplift,
       ROUND(b.baseline_units * c.category_uplift, 0) AS planned_weekly_units,
       o.committed_weekly_units
FROM skus s
JOIN current_baseline b ON b.sku_id = s.sku_id
JOIN category_uplift_cte c ON c.category = s.category
JOIN committed_orders o ON o.sku_id = s.sku_id
ORDER BY s.sku_id;

-- 6(b) Export these exact clean rows as focus_weeks.csv.
WITH ranked AS (
    SELECT s.sku_id, s.category,
           ROW_NUMBER() OVER (PARTITION BY s.category ORDER BY SUM(w.units_sold) DESC, s.sku_id) AS rn
    FROM weekly_sales w JOIN skus s ON s.sku_id=w.sku_id
    WHERE w.week_no BETWEEN 37 AND 40
    GROUP BY s.sku_id, s.category
),
focus_ids AS (SELECT sku_id FROM ranked WHERE rn <= 2)
SELECT w.week_no, w.sku_id, s.sku_name, s.category, w.units_sold
FROM weekly_sales w
JOIN skus s ON s.sku_id = w.sku_id
JOIN focus_ids f ON f.sku_id = w.sku_id
WHERE w.week_no BETWEEN 77 AND 88 AND w.stockout_days = 0
ORDER BY w.sku_id, w.week_no;

-- 6(c) All-weeks sensitivity comparison (no stockout_days filter).
-- All-weeks results: Dry Fruits & Gifting 2.0073; Pooja & Decor 2.8552;
-- Snacks & Beverages 1.3723; Sweets & Mithai 2.2939.
-- These are lower because stock-out weeks record constrained sales, not full latent demand.
WITH pre_all AS (
    SELECT sku_id, AVG(units_sold) AS a
    FROM weekly_sales WHERE week_no BETWEEN 25 AND 36 GROUP BY sku_id
),
fest_all AS (
    SELECT sku_id, AVG(units_sold) AS a
    FROM weekly_sales WHERE week_no BETWEEN 37 AND 40 GROUP BY sku_id
)
SELECT s.category, ROUND(AVG(f.a / p.a), 4) AS category_uplift_all_weeks
FROM skus s
JOIN pre_all p ON p.sku_id=s.sku_id
JOIN fest_all f ON f.sku_id=s.sku_id
GROUP BY s.category
ORDER BY s.category;
