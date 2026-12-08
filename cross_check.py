import sqlite3

def fetch_rows(sql):
    conn = sqlite3.connect("zepto_festive.db")
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql).fetchall()]
    conn.close()
    return rows

# ---- write your code below this line ----
rows = fetch_rows("""
SELECT w.week_no, w.sku_id, s.category, w.units_sold, w.stockout_days, c.season
FROM weekly_sales w
JOIN skus s ON w.sku_id = s.sku_id
JOIN calendar_weeks c ON w.week_no = c.week_no
""")

def clean_values(rows, sku_id, first_week, last_week):
    values = []
    for row in rows:
        if row["sku_id"] == sku_id and first_week <= row["week_no"] <= last_week and row["stockout_days"] == 0:
            values.append(row["units_sold"])
    return values

def mean_of(values):
    return sum(values) / len(values) if values else 0

sku_ids = []
category_by_sku = {}
for row in rows:
    if row["sku_id"] not in sku_ids:
        sku_ids.append(row["sku_id"])
    category_by_sku[row["sku_id"]] = row["category"]

sql_baselines = fetch_rows("""
SELECT sku_id, ROUND(AVG(units_sold), 2) AS b FROM weekly_sales
WHERE week_no BETWEEN 77 AND 88 AND stockout_days = 0 GROUP BY sku_id
""")
sql_baseline_by_sku = {}
for row in sql_baselines:
    sql_baseline_by_sku[row["sku_id"]] = row["b"]

failures = 0
lines = []
for sku_id in sorted(sku_ids):
    values = clean_values(rows, sku_id, 77, 88)
    py_baseline = round(mean_of(values), 2)
    sql_baseline = sql_baseline_by_sku[sku_id]
    if py_baseline == sql_baseline:
        result = "OK"
    else:
        result = "MISMATCH"
        failures += 1
    lines.append(f"SKU {sku_id} | clean weeks {len(values)} | baseline {py_baseline:.2f} | SQL {sql_baseline:.2f} | {result}")

season_total = {}
season_affected = {}
for row in rows:
    season = row["season"]
    season_total[season] = season_total.get(season, 0) + 1
    if row["stockout_days"] > 0:
        season_affected[season] = season_affected.get(season, 0) + 1

sql_incidence = {"Festive": 22.50, "Regular": 6.01}
for season in sorted(season_total):
    pct = round(season_affected.get(season, 0) * 100.0 / season_total[season], 2)
    if pct != sql_incidence[season]:
        failures += 1
    lines.append(f"{season} | stock-out incidence {pct:.2f}%")

uplifts_by_category = {}
for sku_id in sku_ids:
    pre_values = clean_values(rows, sku_id, 25, 36)
    festive_values = clean_values(rows, sku_id, 37, 40)
    if pre_values and festive_values:
        sku_uplift = mean_of(festive_values) / mean_of(pre_values)
        category = category_by_sku[sku_id]
        if category not in uplifts_by_category:
            uplifts_by_category[category] = []
        uplifts_by_category[category].append(sku_uplift)

sql_uplifts = fetch_rows("""
WITH bp AS (SELECT sku_id, AVG(units_sold) AS a FROM weekly_sales WHERE week_no BETWEEN 25 AND 36 AND stockout_days = 0 GROUP BY sku_id),
fp AS (SELECT sku_id, AVG(units_sold) AS a FROM weekly_sales WHERE week_no BETWEEN 37 AND 40 AND stockout_days = 0 GROUP BY sku_id)
SELECT s.category, AVG(fp.a / bp.a) AS u FROM skus s JOIN bp ON s.sku_id = bp.sku_id JOIN fp ON s.sku_id = fp.sku_id GROUP BY s.category
""")
sql_uplift_by_category = {}
for row in sql_uplifts:
    sql_uplift_by_category[row["category"]] = row["u"]

for category in sorted(uplifts_by_category):
    py_uplift = mean_of(uplifts_by_category[category])
    sql_uplift = sql_uplift_by_category[category]
    if abs(py_uplift - sql_uplift) < 0.0001:
        result = "OK"
    else:
        result = "MISMATCH"
        failures += 1
    lines.append(f"{category} | uplift {py_uplift:.4f} | SQL {sql_uplift:.4f} | {result}")

lines.append("ALL CHECKS PASSED" if failures == 0 else f"CHECKS FAILED: {failures}")
print("\n".join(lines))
