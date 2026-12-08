-- Hold-back validation: baseline from clean weeks 73–84 vs actual all-row average weeks 85–88
WITH holdback_baseline AS (
    SELECT sku_id, AVG(units_sold) AS baseline_units
    FROM weekly_sales
    WHERE week_no BETWEEN 73 AND 84 AND stockout_days = 0
    GROUP BY sku_id
),
holdback_actual AS (
    SELECT sku_id, AVG(units_sold) AS actual_units
    FROM weekly_sales
    WHERE week_no BETWEEN 85 AND 88
    GROUP BY sku_id
)
SELECT s.category,
       COUNT(*) AS sku_count,
       ROUND(AVG((a.actual_units - b.baseline_units) * 100.0 / b.baseline_units), 2) AS avg_gap_pct
FROM holdback_baseline b
JOIN holdback_actual a ON a.sku_id=b.sku_id
JOIN skus s ON s.sku_id=b.sku_id
GROUP BY s.category
ORDER BY s.category;
