-- Expected verification results:
-- skus: 21
-- calendar_weeks: 92
-- weekly_sales: 1760
-- committed_orders: 20
-- season counts: Festive 8, Regular 84

SELECT COUNT(*) AS sku_count FROM skus;
SELECT COUNT(*) AS calendar_week_count FROM calendar_weeks;
SELECT COUNT(*) AS weekly_sales_count FROM weekly_sales;
SELECT COUNT(*) AS committed_order_count FROM committed_orders;
SELECT season, COUNT(*) AS week_count
FROM calendar_weeks
GROUP BY season
ORDER BY season;
