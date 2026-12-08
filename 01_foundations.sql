-- 1(a) WHERE: SKUs in Pooja & Decor
SELECT * FROM skus WHERE category = 'Pooja & Decor';

-- 1(b) DISTINCT: categories
SELECT DISTINCT category FROM skus ORDER BY category;

-- 1(c) ORDER BY + LIMIT: three highest-priced SKUs
SELECT sku_id, sku_name, unit_price_inr
FROM skus ORDER BY unit_price_inr DESC, sku_id LIMIT 3;

-- 1(d) IN: Sweets & Mithai or Pooja & Decor
SELECT * FROM skus
WHERE category IN ('Sweets & Mithai', 'Pooja & Decor')
ORDER BY sku_id;

-- 1(e) BETWEEN: prices from 100 to 300 INR inclusive
SELECT * FROM skus
WHERE unit_price_inr BETWEEN 100 AND 300
ORDER BY unit_price_inr, sku_id;

-- 1(f) LIKE: SKU name contains Box
SELECT * FROM skus WHERE sku_name LIKE '%Box%' ORDER BY sku_id;

-- 1(g) IS NULL: no confirmed lead time
SELECT * FROM skus WHERE lead_time_days IS NULL;

-- 1(h) alias and ROUND: illustrative tax amount
SELECT sku_id, sku_name, unit_price_inr,
       ROUND(unit_price_inr * 0.18, 2) AS tax_amount
FROM skus ORDER BY sku_id;
