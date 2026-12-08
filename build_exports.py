import csv
import sqlite3
conn=sqlite3.connect("zepto_festive.db")
conn.row_factory=sqlite3.Row
plan_sql="""
WITH pre_festive AS (
 SELECT sku_id,AVG(units_sold) pre_festive_avg FROM weekly_sales
 WHERE week_no BETWEEN 25 AND 36 AND stockout_days=0 GROUP BY sku_id
), festive AS (
 SELECT sku_id,AVG(units_sold) festive_avg FROM weekly_sales
 WHERE week_no BETWEEN 37 AND 40 AND stockout_days=0 GROUP BY sku_id
), sku_uplift AS (
 SELECT p.sku_id,f.festive_avg/p.pre_festive_avg sku_uplift
 FROM pre_festive p JOIN festive f ON f.sku_id=p.sku_id
), category_uplift AS (
 SELECT s.category,AVG(u.sku_uplift) category_uplift
 FROM sku_uplift u JOIN skus s ON s.sku_id=u.sku_id GROUP BY s.category
), current_baseline AS (
 SELECT sku_id,COUNT(*) clean_weeks,AVG(units_sold) baseline_units
 FROM weekly_sales WHERE week_no BETWEEN 77 AND 88 AND stockout_days=0 GROUP BY sku_id
)
SELECT s.sku_id,s.sku_name,s.category,b.clean_weeks,ROUND(b.baseline_units,2) baseline_units,
 ROUND(c.category_uplift,4) category_uplift,ROUND(b.baseline_units*c.category_uplift,0) planned_weekly_units,
 o.committed_weekly_units
FROM skus s JOIN current_baseline b ON b.sku_id=s.sku_id
JOIN category_uplift c ON c.category=s.category
JOIN committed_orders o ON o.sku_id=s.sku_id ORDER BY s.sku_id
"""
plan=[dict(r) for r in conn.execute(plan_sql)]
with open("sku_plan.csv","w",newline="",encoding="utf-8") as f:
 w=csv.DictWriter(f,fieldnames=["sku_id","sku_name","category","clean_weeks","baseline_units","category_uplift","planned_weekly_units","committed_weekly_units"])
 w.writeheader(); w.writerows(plan)
focus_sql="""
WITH ranked AS (
 SELECT s.sku_id,s.category,ROW_NUMBER() OVER(PARTITION BY s.category ORDER BY SUM(w.units_sold) DESC,s.sku_id) rn
 FROM weekly_sales w JOIN skus s ON s.sku_id=w.sku_id
 WHERE w.week_no BETWEEN 37 AND 40 GROUP BY s.sku_id,s.category
), focus_ids AS (SELECT sku_id FROM ranked WHERE rn<=2)
SELECT w.week_no,w.sku_id,s.sku_name,s.category,w.units_sold
FROM weekly_sales w JOIN skus s ON s.sku_id=w.sku_id JOIN focus_ids f ON f.sku_id=w.sku_id
WHERE w.week_no BETWEEN 77 AND 88 AND w.stockout_days=0 ORDER BY w.sku_id,w.week_no
"""
focus=[dict(r) for r in conn.execute(focus_sql)]
with open("focus_weeks.csv","w",newline="",encoding="utf-8") as f:
 w=csv.DictWriter(f,fieldnames=["week_no","sku_id","sku_name","category","units_sold"])
 w.writeheader(); w.writerows(focus)
conn.close()
print(f"Exported {len(plan)} plan rows and {len(focus)} focus-week rows.")
